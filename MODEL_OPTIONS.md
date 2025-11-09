# Gemini Model Options

You can change the Gemini model by setting `GEMINI_MODEL` in your `.env` file.

## Available Models

### Gemini 2.5 Flash (Recommended)
```
GEMINI_MODEL=gemini-2.0-flash-exp
```
or
```
GEMINI_MODEL=gemini-2.0-flash
```

### Gemini 2.5 Flash Lite
```
GEMINI_MODEL=gemini-2.0-flash-lite-exp
```
or
```
GEMINI_MODEL=gemini-2.0-flash-lite
```

### Gemini 1.5 Flash (Fallback)
```
GEMINI_MODEL=gemini-1.5-flash
```

### Gemini 1.5 Pro
```
GEMINI_MODEL=gemini-1.5-pro
```

## How to Change

1. Open your `.env` file
2. Add or update the line:
   ```
   GEMINI_MODEL=gemini-2.0-flash-exp
   ```
3. Restart the application

## Default

If `GEMINI_MODEL` is not set in `.env`, the system will default to `gemini-2.0-flash-exp` (Gemini 2.5 Flash).

## Note

If the specified model is not available, the system will automatically try fallback models in this order:
1. gemini-2.0-flash-exp
2. gemini-2.0-flash
3. gemini-1.5-flash
4. gemini-1.5-pro


