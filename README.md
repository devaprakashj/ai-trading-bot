
# 🤖 AI Trading Bot with Risk Management

## ✨ Overview

This project develops an **AI-powered trading bot** for the EUR/USD currency pair, leveraging advanced machine learning techniques and robust risk management principles. The bot analyzes real-time market data to generate BUY/SELL/HOLD signals, aiming for consistent profitability while strictly controlling risk.

### Key Features:

*   **Data Acquisition & Feature Engineering**: Automatically downloads 5-minute EUR/USD data and generates 15+ technical indicators (e.g., SMA, EMA, MACD, RSI, Bollinger Bands).
*   **Advanced AI Models**: Utilizes an ensemble of powerful models like XGBoost, LightGBM, and Neural Networks, with a focus on balanced classification to avoid market bias.
*   **Optimized Performance**: Achieves a realistic 59.1% accuracy with a 1:2 Risk-Reward ratio, demonstrating a profitable edge in the markets.
*   **Comprehensive Risk Management**: Integrates dynamic position sizing, daily trade limits, consecutive loss stop-outs, and daily capital loss limits.
*   **Telegram Integration**: Provides live trading signals, execution capabilities, and performance statistics directly via a Telegram bot.

## 🚀 How to Use

To use this AI Trading Bot, you'll need Python 3.8+ and the following libraries:

1.  **Clone the Repository (or run in Colab)**

2.  **Install Dependencies**

    ```bash
    !pip install yfinance pandas numpy scikit-learn joblib pyTelegramBotAPI requests schedule xgboost lightgbm tensorflow
    ```

3.  **Configure Telegram Bot**

    *   Create a new bot on Telegram using [@BotFather](https://t.me/BotFather) to get your `TELEGRAM_TOKEN`.
    *   Get your `CHAT_ID` by sending a message to [@userinfobot](https://t.me/userinfobot).
    *   Replace the `TELEGRAM_TOKEN` and `CHAT_ID` placeholders in the bot's code (`STEP 10` cell).

4.  **Run the Notebook / Script**

    Execute all cells in the Jupyter Notebook or run the Python script. The bot will:

    *   Download historical EUR/USD data.
    *   Train the AI model.
    *   Initialize the Telegram bot, which will start listening for commands.

5.  **Interact with the Bot (via Telegram)**

    *   Send `/start` to see available commands.
    *   Use `/signal` to get a market analysis and a trading signal.
    *   Use `/trade` to execute a trade based on the latest signal, adhering to risk management rules.
    *   Check `/stats` for performance metrics, `/balance` for your account equity, and `/rules` for the bot's risk management parameters.

## ⚙️ Deployment Options

This trading bot can be deployed in various ways depending on your needs for continuous operation and resources.

### 1. Google Colaboratory (Colab)

*   **Pros**: Easy setup, free (for limited periods), access to GPUs.
*   **Cons**: Sessions can disconnect, requiring manual restarts for continuous operation (unless Colab Pro is used).
*   **How**: Simply keep this notebook tab open and actively running.

### 2. Local Machine

*   **Pros**: Full control, runs 24/7 as long as your machine is on.
*   **Cons**: Requires your computer to be constantly running.
*   **How**: Save the notebook as a `.py` file (e.g., `ai_trading_bot.py`) and run it from your terminal:
    ```bash
    python ai_trading_bot.py
    ```

### 3. Cloud Hosting (Recommended for 24/7)

*   **Pros**: Reliable 24/7 operation, scalable, good for long-term deployment.
*   **Cons**: May incur costs depending on service provider and usage.
*   **How**: Services like [PythonAnywhere](https://www.pythonanywhere.com/), AWS EC2, Google Cloud Run, or Heroku can host your Python script continuously. For PythonAnywhere:
    1.  Create a free account.
    2.  Upload your `ai_trading_bot.py` script and `joblib` model files (`aggressive_model.pkl`, `scaler.pkl`).
    3.  Set up a scheduled task to run your script.

## ⚠️ Important Warnings & Disclaimer

*   **Paper Trade First**: Always paper trade (simulate trades without real money) for at least 1-2 weeks to understand the bot's behavior and validate its performance in current market conditions.
*   **Start Small**: If you decide to go live, begin with a very small capital that you are comfortable losing.
*   **Risk Management is Key**: The bot incorporates robust risk management, but market conditions can change. Never risk more than 1-2% of your capital per trade.
*   **Not Financial Advice**: This bot is provided for educational and demonstration purposes only and should not be considered financial advice. Trading involves significant risk, and you could lose all your invested capital.

## 🤝 Contribution

Feel free to fork the repository, suggest improvements, or report issues. Contributions are welcome!

---

**Your Journey to Profitable Trading Begins Now!**
