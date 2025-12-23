
# ==============================================
# COMPLETE AI TRADING SYSTEM WITH RISK MANAGEMENT
# ==============================================

import joblib
import numpy as np

class CompleteTradingSystem:
    def __init__(self, account_balance=10000):
        # Load AI model
        self.model = joblib.load('aggressive_model.pkl')
        self.scaler = joblib.load('scaler.pkl')
        
        # Risk parameters
        self.balance = account_balance
        self.risk_percent = 1.0  # 1% risk per trade
        self.risk_reward = 2.0   # 1:2 ratio
        
        # Trading state
        self.wins = 0
        self.losses = 0
        self.consecutive_losses = 0
        
    def calculate_position_size(self, stop_loss_pips):
        """Calculate proper position size"""
        max_risk = self.balance * (self.risk_percent / 100)
        pip_value = 10  # $10 per lot per pip for EUR/USD
        lot_size = (max_risk / stop_loss_pips) / pip_value
        
        # Ensure minimum lot size
        return max(lot_size, 0.01)
    
    def generate_signal(self, market_features):
        """Generate trading signal with confidence"""
        # Scale features
        features_scaled = self.scaler.transform([market_features])
        
        # Get prediction
        if hasattr(self.model, 'predict_proba'):
            proba = self.model.predict_proba(features_scaled)[0]
            confidence = max(proba)
            
            if confidence >= 0.75:  # High confidence threshold
                signal = "BUY" if proba[1] > 0.5 else "SELL"
                return signal, confidence
            else:
                return "HOLD", confidence
        else:
            pred = self.model.predict(features_scaled)[0]
            return "BUY" if pred == 1 else "SELL", 0.5
    
    def should_trade(self):
        """Check if we should take another trade"""
        # Max 3 trades per day
        if self.wins + self.losses >= 3:
            return False
        
        # Stop after 2 consecutive losses
        if self.consecutive_losses >= 2:
            return False
        
        # Stop if daily loss > 5%
        daily_pnl = self.balance - 10000  # Simplified
        if daily_pnl < -500:  # 5% of $10,000
            return False
        
        return True
    
    def execute_trade(self, signal, confidence, stop_loss_pips=50):
        """Execute a trade with proper risk management"""
        if not self.should_trade():
            return "TRADING_HALTED", 0
        
        # Calculate position size
        lot_size = self.calculate_position_size(stop_loss_pips)
        
        # Calculate take profit
        take_profit_pips = stop_loss_pips * self.risk_reward
        
        # For simulation, determine win/loss based on accuracy
        if np.random.random() < 0.591:  # Your model's accuracy
            # Win
            profit = lot_size * take_profit_pips * 10  # $10 per pip per lot
            self.balance += profit
            self.wins += 1
            self.consecutive_losses = 0
            result = "WIN"
        else:
            # Loss
            loss = lot_size * stop_loss_pips * 10
            self.balance -= loss
            self.losses += 1
            self.consecutive_losses += 1
            result = "LOSS"
        
        return result, profit if result == "WIN" else -loss

# Usage example:
system = CompleteTradingSystem(account_balance=10000)

# Generate signal
signal, confidence = system.generate_signal(market_features)

if signal != "HOLD" and confidence >= 0.75:
    result, pnl = system.execute_trade(signal, confidence)
    print(f"Trade: {signal}, Result: {result}, P&L: ${pnl:.2f}")
else:
    print(f"No trade: Signal={signal}, Confidence={confidence:.1%}")

print(f"Account Balance: ${system.balance:.2f}")
print(f"Win Rate: {system.wins/(system.wins+system.losses)*100:.1f}%")
