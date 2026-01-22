# Razorpay Payment Integration Setup Guide

This guide will help you set up Razorpay payment gateway for your checkout process.

## Prerequisites

1. A Razorpay account (Sign up at https://razorpay.com/)
2. Access to Razorpay Dashboard (https://dashboard.razorpay.com/)

## Step 1: Create Razorpay Account

1. Go to https://razorpay.com/
2. Click "Sign Up" and create an account
3. Complete the KYC verification process

## Step 2: Get API Keys

1. Log in to Razorpay Dashboard: https://dashboard.razorpay.com/
2. Go to **Settings** → **API Keys**
3. You'll see:
   - **Key ID** (starts with `rzp_test_` for test mode or `rzp_live_` for live mode)
   - **Key Secret** (click "Reveal" to see it)

**Note**: 
- Use **Test Mode** for development/testing
- Use **Live Mode** for production (requires account activation)

## Step 3: Configure Environment Variables

Create a `.env` file in your project root (or set environment variables):

```env
RAZORPAY_KEY_ID=rzp_test_xxxxxxxxxxxxx
RAZORPAY_KEY_SECRET=your_key_secret_here
```

Or set them in your system environment:

**Windows (PowerShell):**
```powershell
$env:RAZORPAY_KEY_ID="rzp_test_xxxxxxxxxxxxx"
$env:RAZORPAY_KEY_SECRET="your_key_secret_here"
```

**Linux/Mac:**
```bash
export RAZORPAY_KEY_ID="rzp_test_xxxxxxxxxxxxx"
export RAZORPAY_KEY_SECRET="your_key_secret_here"
```

## Step 4: Install Razorpay Package

```bash
pip install razorpay
```

Or install from requirements.txt:
```bash
pip install -r requirements.txt
```

## Step 5: Update Settings

The settings are already configured in `FW/settings.py`:
- `RAZORPAY_KEY_ID` - Your Razorpay Key ID
- `RAZORPAY_KEY_SECRET` - Your Razorpay Key Secret

## Step 6: Test the Integration

1. Start your Django server:
   ```bash
   python manage.py runserver
   ```

2. Add items to cart and go to checkout

3. Click "Pay with Razorpay" button

4. You'll be redirected to Razorpay checkout

5. Use test card details:
   - **Card Number**: `4111 1111 1111 1111`
   - **Expiry**: Any future date (e.g., `12/25`)
   - **CVV**: Any 3 digits (e.g., `123`)
   - **Name**: Any name

6. Complete the payment

## Payment Flow

1. **User clicks "Pay with Razorpay"**
   - Frontend calls `/payment/create-order/`
   - Backend creates Razorpay order
   - Returns order details to frontend

2. **Razorpay Checkout Opens**
   - User enters payment details
   - Razorpay processes payment

3. **Payment Success**
   - Razorpay calls success handler
   - Backend verifies payment signature
   - Creates order and payment records
   - Clears cart
   - Redirects to orders page

4. **Payment Failure**
   - User is shown error message
   - Can retry payment or go back to cart

## API Endpoints

- `POST /payment/create-order/` - Create Razorpay order
- `POST /payment/success/` - Handle successful payment
- `GET /payment/failure/` - Handle failed payment

## Security Notes

1. **Never commit API keys** to version control
2. Use **environment variables** for sensitive data
3. **Verify payment signature** on backend (already implemented)
4. Use **HTTPS** in production
5. Keep **Key Secret** secure - never expose it in frontend

## Test Cards

### Successful Payment
- Card: `4111 1111 1111 1111`
- Expiry: Any future date
- CVV: Any 3 digits

### Failed Payment
- Card: `4000 0000 0000 0002`
- Expiry: Any future date
- CVV: Any 3 digits

### 3D Secure
- Card: `4012 0010 3714 1112`
- Expiry: Any future date
- CVV: Any 3 digits

## Production Deployment

1. **Switch to Live Mode**:
   - Complete KYC verification
   - Get live API keys from dashboard
   - Update environment variables

2. **Webhook Setup** (Optional but recommended):
   - Go to Settings → Webhooks
   - Add webhook URL: `https://yourdomain.com/razorpay/webhook/`
   - Subscribe to events: `payment.captured`, `payment.failed`

3. **Enable Signature Verification**:
   - Already implemented in the code
   - Ensures payment authenticity

4. **Monitor Transactions**:
   - Check Razorpay Dashboard regularly
   - Set up email notifications
   - Monitor failed payments

## Troubleshooting

### Payment not initializing
- Check if API keys are set correctly
- Verify Razorpay script is loaded: `https://checkout.razorpay.com/v1/checkout.js`
- Check browser console for errors

### Payment signature verification fails
- Ensure Key Secret is correct
- Check if payment details are being sent correctly
- Verify backend is receiving all required fields

### Order not created after payment
- Check database connection
- Verify Cart and CartItem models
- Check server logs for errors

### Test mode vs Live mode
- Test mode: Use test API keys (starts with `rzp_test_`)
- Live mode: Use live API keys (starts with `rzp_live_`)
- Test mode doesn't process real payments

## Support

- Razorpay Documentation: https://razorpay.com/docs/
- Razorpay Dashboard: https://dashboard.razorpay.com/
- Support: support@razorpay.com
