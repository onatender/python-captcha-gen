# Captcha Creator 🛡️

A Python-based captcha generator with advanced security features.

## Features

- **Random Character Heights**: Each character has a unique vertical position and font size
- **Sine Wave Distortion**: Text is warped with random amplitude, frequency, and phase
- **Semi-Transparent Shapes**: 7-8 random circles and rectangles overlay the text
- **Noise Effect**: Random pixel noise with varying density

## Requirements

```
pip install Pillow
```

## Usage

```python
python create_captcha.py
```

This generates a `captcha.jpg` file with a random 5-character alphanumeric captcha.

## Example Output

Each run produces a unique captcha with:
- Random text (5 alphanumeric characters)
- Varying character heights and sizes
- Different color shapes overlaying the text
- Randomized distortion and noise

## License

MIT
