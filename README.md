# Electromagnetic chess board

Early software for a chess board that moves its own pieces with coils under the squares, so that you can play an online opponent on a real board.

- `CoilControl.py` runs on a Raspberry Pi CM4. It finds Adafruit motor driver HATs on the I2C bus and pulses each coil. Running it tests every coil in turn.
- `LiChessConnection.py` is a sketch of the Lichess connection through `berserk`. It needs your own API token and is not finished.

The coil field and force model is in [biot-savart-force](https://github.com/imad151/biot-savart-force).
