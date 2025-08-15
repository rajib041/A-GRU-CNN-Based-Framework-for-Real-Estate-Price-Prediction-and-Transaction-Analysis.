import tensorflow as tf
from tensorflow import keras
from tensorflow.keras import layers, models, optimizers, callbacks
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

class GRUCNNModel:
    """
    GRU-CNN hybrid model for real estate price prediction
    """
    
    def __init__(self, input_shape, sequence_length=10, learning_rate=0.001):
        self.input_shape = input_shape
        self.sequence_length = sequence_length
        self.learning_rate = learning_rate
        self.model = None
        self.history = None
        
    def build_model(self, cnn_filters=[32, 64, 128], cnn_kernel_size=3, 
                   gru_units=[128, 64], dense_units=[128, 64], dropout_rate=0.3):
        """
        Build GRU-CNN hybrid model
        """
        # Input layer
        input_layer = layers.Input(shape=self.input_shape)
        
        # CNN layers for feature extraction
        x = input_layer
        
        # Reshape for CNN if needed (add channel dimension)
        if len(self.input_shape) == 2:
            x = layers.Reshape((self.input_shape[0], self.input_shape[1], 1))(x)
        
        # CNN layers
        for i, filters in enumerate(cnn_filters):
            x = layers.Conv2D(
                filters=filters,
                kernel_size=(cnn_kernel_size, cnn_kernel_size),
                activation='relu',
                padding='same',
                name=f'conv2d_{i+1}'
            )(x)
            x = layers.BatchNormalization()(x)
            x = layers.MaxPooling2D(pool_size=(2, 2))(x)
            x = layers.Dropout(dropout_rate)(x)
        
        # Global average pooling to reduce spatial dimensions
        x = layers.GlobalAveragePooling2D()(x)
        
        # Reshape for GRU layers
        # Assuming we want to treat the flattened CNN output as a sequence
        sequence_length = x.shape[1] // 4  # Adjust based on your needs
        if sequence_length > 0:
            x = layers.Reshape((sequence_length, -1))(x)
        else:
            # If sequence is too short, create a simple sequence
            x = layers.Reshape((1, -1))(x)
        
        # GRU layers for temporal modeling
        for i, units in enumerate(gru_units):
            return_sequences = i < len(gru_units) - 1  # Only last GRU layer doesn't return sequences
            x = layers.GRU(
                units=units,
                return_sequences=return_sequences,
                dropout=dropout_rate,
                recurrent_dropout=dropout_rate,
                name=f'gru_{i+1}'
            )(x)
            x = layers.BatchNormalization()(x)
        
        # Dense layers for final prediction
        for i, units in enumerate(dense_units):
            x = layers.Dense(units, activation='relu', name=f'dense_{i+1}')(x)
            x = layers.BatchNormalization()(x)
            x = layers.Dropout(dropout_rate)(x)
        
        # Output layer
        output_layer = layers.Dense(1, activation='linear', name='output')(x)
        
        # Create model
        self.model = models.Model(inputs=input_layer, outputs=output_layer)
        
        # Compile model
        self.model.compile(
            optimizer=optimizers.Adam(learning_rate=self.learning_rate),
            loss='mse',
            metrics=['mae']
        )
        
        return self.model
    
    def build_simple_model(self, input_shape):
        """
        Build a simpler GRU-CNN model for easier training
        """
        # Input layer
        input_layer = layers.Input(shape=input_shape)
        
        # CNN layers
        x = layers.Conv1D(filters=64, kernel_size=3, activation='relu', padding='same')(input_layer)
        x = layers.BatchNormalization()(x)
        x = layers.MaxPooling1D(pool_size=2)(x)
        x = layers.Dropout(0.3)(x)
        
        x = layers.Conv1D(filters=128, kernel_size=3, activation='relu', padding='same')(x)
        x = layers.BatchNormalization()(x)
        x = layers.MaxPooling1D(pool_size=2)(x)
        x = layers.Dropout(0.3)(x)
        
        # GRU layers
        x = layers.GRU(128, return_sequences=True, dropout=0.3, recurrent_dropout=0.3)(x)
        x = layers.BatchNormalization()(x)
        x = layers.GRU(64, dropout=0.3, recurrent_dropout=0.3)(x)
        x = layers.BatchNormalization()(x)
        
        # Dense layers
        x = layers.Dense(128, activation='relu')(x)
        x = layers.BatchNormalization()(x)
        x = layers.Dropout(0.3)(x)
        
        x = layers.Dense(64, activation='relu')(x)
        x = layers.BatchNormalization()(x)
        x = layers.Dropout(0.3)(x)
        
        # Output layer
        output_layer = layers.Dense(1, activation='linear')(x)
        
        # Create model
        self.model = models.Model(inputs=input_layer, outputs=output_layer)
        
        # Compile model
        self.model.compile(
            optimizer=optimizers.Adam(learning_rate=self.learning_rate),
            loss='mse',
            metrics=['mae']
        )
        
        return self.model
    
    def train(self, X_train, y_train, X_val, y_val, 
              epochs=100, batch_size=32, patience=15, verbose=1):
        """
        Train the model with early stopping
        """
        # Early stopping callback
        early_stopping = callbacks.EarlyStopping(
            monitor='val_loss',
            patience=patience,
            restore_best_weights=True,
            verbose=verbose
        )
        
        # Reduce learning rate on plateau
        reduce_lr = callbacks.ReduceLROnPlateau(
            monitor='val_loss',
            factor=0.5,
            patience=10,
            min_lr=1e-7,
            verbose=verbose
        )
        
        # Model checkpoint
        checkpoint = callbacks.ModelCheckpoint(
            'best_model.h5',
            monitor='val_loss',
            save_best_only=True,
            verbose=verbose
        )
        
        # Train the model
        self.history = self.model.fit(
            X_train, y_train,
            validation_data=(X_val, y_val),
            epochs=epochs,
            batch_size=batch_size,
            callbacks=[early_stopping, reduce_lr, checkpoint],
            verbose=verbose
        )
        
        return self.history
    
    def predict(self, X):
        """
        Make predictions
        """
        return self.model.predict(X)
    
    def evaluate(self, X_test, y_test):
        """
        Evaluate model performance
        """
        predictions = self.predict(X_test)
        
        # Calculate metrics
        mse = np.mean((y_test - predictions.flatten()) ** 2)
        rmse = np.sqrt(mse)
        mae = np.mean(np.abs(y_test - predictions.flatten()))
        
        # R² score
        ss_res = np.sum((y_test - predictions.flatten()) ** 2)
        ss_tot = np.sum((y_test - np.mean(y_test)) ** 2)
        r2 = 1 - (ss_res / ss_tot)
        
        return {
            'mse': mse,
            'rmse': rmse,
            'mae': mae,
            'r2': r2,
            'predictions': predictions.flatten()
        }
    
    def plot_training_history(self):
        """
        Plot training history
        """
        if self.history is None:
            print("No training history available. Train the model first.")
            return
        
        fig, axes = plt.subplots(1, 2, figsize=(15, 5))
        
        # Plot loss
        axes[0].plot(self.history.history['loss'], label='Training Loss')
        axes[0].plot(self.history.history['val_loss'], label='Validation Loss')
        axes[0].set_title('Model Loss')
        axes[0].set_xlabel('Epoch')
        axes[0].set_ylabel('Loss')
        axes[0].legend()
        axes[0].grid(True)
        
        # Plot MAE
        axes[1].plot(self.history.history['mae'], label='Training MAE')
        axes[1].plot(self.history.history['val_mae'], label='Validation MAE')
        axes[1].set_title('Model MAE')
        axes[1].set_xlabel('Epoch')
        axes[1].set_ylabel('MAE')
        axes[1].legend()
        axes[1].grid(True)
        
        plt.tight_layout()
        plt.show()
    
    def plot_predictions_vs_actual(self, y_test, predictions):
        """
        Plot predictions vs actual values
        """
        plt.figure(figsize=(10, 6))
        plt.scatter(y_test, predictions, alpha=0.6)
        plt.plot([y_test.min(), y_test.max()], [y_test.min(), y_test.max()], 'r--', lw=2)
        plt.xlabel('Actual Values')
        plt.ylabel('Predicted Values')
        plt.title('Predictions vs Actual Values')
        plt.grid(True)
        plt.show()
        
        # Residual plot
        residuals = y_test - predictions
        plt.figure(figsize=(10, 6))
        plt.scatter(predictions, residuals, alpha=0.6)
        plt.axhline(y=0, color='r', linestyle='--')
        plt.xlabel('Predicted Values')
        plt.ylabel('Residuals')
        plt.title('Residual Plot')
        plt.grid(True)
        plt.show()
    
    def save_model(self, filepath):
        """
        Save the trained model
        """
        self.model.save(filepath)
        print(f"Model saved to {filepath}")
    
    def load_model(self, filepath):
        """
        Load a trained model
        """
        self.model = models.load_model(filepath)
        print(f"Model loaded from {filepath}") 