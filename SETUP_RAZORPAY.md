# Quick Razorpay Setup Guide

## Method 1: Set Environment Variables (RECOMMENDED)

### Windows (PowerShell):
```powershell
$env:RAZORPAY_KEY_ID="rzp_test_xxxxxxxxxxxxx"
$env:RAZORPAY_KEY_SECRET="your_key_secret_here"
```

### Windows (Command Prompt):
```cmd
set RAZORPAY_KEY_ID=rzp_test_xxxxxxxxxxxxx
set RAZORPAY_KEY_SECRET=your_key_secret_here
```

### Linux/Mac:
```bash
export RAZORPAY_KEY_ID="rzp_test_xxxxxxxxxxxxx"
export RAZORPAY_KEY_SECRET="your_key_secret_here"
```

## Method 2: Set Directly in settings.py (FOR TESTING ONLY)

1. Open `FW/settings.py`
2. Find the Razorpay configuration section (around line 163)
3. Uncomment and add your keys:

```python
# Option 2: Set directly here for testing (ONLY FOR DEVELOPMENT)
RAZORPAY_KEY_ID = 'rzp_test_xxxxxxxxxxxxx'  # Your Razorpay Key ID
RAZORPAY_KEY_SECRET = 'your_key_secret_here'  # Your Razorpay Key Secret
```

## How to Get Your Razorpay Keys:

1. Go to https://dashboard.razorpay.com/
2. Sign in or create an account
3. Go to **Settings** → **API Keys**
4. You'll see:
   - **Key ID** (starts with `rzp_test_` for test mode)
   - **Key Secret** (click "Reveal" to see it)
5. Copy both values

## Test Keys (For Testing Only):

If you don't have Razorpay account yet, you can use these test keys for development:
- **Key ID**: `rzp_test_1DP5mmOlF5G5ag`
- **Key Secret**: `DummySecretKeyForTesting`

**Note**: These are dummy keys and won't process real payments. You need real keys from Razorpay dashboard.

## Verify Setup:

After setting the keys, restart your Django server:
```bash
python manage.py runserver
```

You should see no warning messages about Razorpay configuration.

## Security Note:

⚠️ **NEVER commit your actual keys to version control!**
- Use environment variables for production
- Add `.env` file to `.gitignore` if using environment variables
- Never push real keys to GitHub or any public repository
