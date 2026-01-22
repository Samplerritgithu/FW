# WhatsApp Chat Integration Setup Guide

This guide will help you set up the WhatsApp Business Cloud API integration for your website.

## Prerequisites

1. A Facebook Business Account
2. A WhatsApp Business Account
3. Access to Meta for Developers (https://developers.facebook.com/)

## Step 1: Create a Meta App

1. Go to https://developers.facebook.com/
2. Click "My Apps" → "Create App"
3. Select "Business" as the app type
4. Fill in app details and create the app

## Step 2: Add WhatsApp Product

1. In your app dashboard, click "Add Product"
2. Find "WhatsApp" and click "Set Up"
3. Follow the setup wizard

## Step 3: Get Your Credentials

1. **Phone Number ID**: 
   - Go to WhatsApp → API Setup
   - Copy the "Phone number ID"

2. **Access Token**:
   - Go to WhatsApp → API Setup
   - Click "Temporary access token" (for testing)
   - For production, create a System User and generate a permanent token
   - Copy the access token

3. **Webhook Verify Token**:
   - Create a random string (e.g., `whatsapp_verify_token_123`)
   - This will be used to verify webhook requests

## Step 4: Configure Environment Variables

Create a `.env` file in your project root (or set environment variables):

```env
WHATSAPP_ACCESS_TOKEN=your_access_token_here
WHATSAPP_PHONE_NUMBER_ID=your_phone_number_id_here
WHATSAPP_WEBHOOK_VERIFY_TOKEN=your_verify_token_here
WHATSAPP_RECIPIENT_NUMBER=+919618394701
```

Or set them in your system environment:

**Windows (PowerShell):**
```powershell
$env:WHATSAPP_ACCESS_TOKEN="your_access_token_here"
$env:WHATSAPP_PHONE_NUMBER_ID="your_phone_number_id_here"
$env:WHATSAPP_WEBHOOK_VERIFY_TOKEN="your_verify_token_here"
$env:WHATSAPP_RECIPIENT_NUMBER="+919618394701"
```

**Linux/Mac:**
```bash
export WHATSAPP_ACCESS_TOKEN="your_access_token_here"
export WHATSAPP_PHONE_NUMBER_ID="your_phone_number_id_here"
export WHATSAPP_WEBHOOK_VERIFY_TOKEN="your_verify_token_here"
export WHATSAPP_RECIPIENT_NUMBER="+919618394701"
```

## Step 5: Set Up Webhook

1. **Get your webhook URL**:
   - Your webhook URL should be: `https://yourdomain.com/whatsapp/webhook/`
   - For local testing, use ngrok: `https://your-ngrok-url.ngrok.io/whatsapp/webhook/`

2. **Configure Webhook in Meta**:
   - Go to WhatsApp → Configuration
   - Click "Edit" on Webhook
   - Enter your webhook URL
   - Enter your verify token (same as WHATSAPP_WEBHOOK_VERIFY_TOKEN)
   - Subscribe to `messages` field

3. **Verify Webhook**:
   - Meta will send a GET request to verify
   - The webhook endpoint should return the challenge

## Step 6: Run Migrations

Create and apply the database migration for WhatsApp chat:

```bash
python manage.py makemigrations
python manage.py migrate
```

## Step 7: Install Dependencies

```bash
pip install requests
```

## Step 8: Test the Integration

1. Start your Django server:
   ```bash
   python manage.py runserver
   ```

2. Open your website and click the WhatsApp button

3. Type "Hi" and send

4. Check the WhatsApp number (+919618394701) - you should receive the message

## API Endpoints

- `POST /whatsapp/send-message/` - Send message to WhatsApp
- `POST /whatsapp/webhook/` - Receive incoming WhatsApp messages
- `GET /whatsapp/chat-history/?session_id=xxx` - Get chat history
- `GET /whatsapp/check-messages/?session_id=xxx` - Check for new messages

## Security Notes

1. **Never commit your `.env` file** to version control
2. Use **permanent access tokens** for production
3. **Verify webhook signatures** in production (currently optional)
4. Use **HTTPS** for webhook URLs in production
5. Consider rate limiting for API endpoints

## Troubleshooting

### Messages not sending
- Check if ACCESS_TOKEN and PHONE_NUMBER_ID are set correctly
- Verify the phone number format (should be without + and spaces)
- Check Meta App permissions

### Webhook not receiving messages
- Verify webhook URL is accessible
- Check webhook subscription in Meta dashboard
- Ensure verify token matches
- Check server logs for errors

### Database errors
- Run migrations: `python manage.py migrate`
- Check database connection

## Production Deployment

1. Use permanent access tokens (System User)
2. Set up proper webhook URL with HTTPS
3. Enable webhook signature verification
4. Use environment variables (not hardcoded values)
5. Set up monitoring and logging
6. Consider using a message queue for reliability

## Support

For WhatsApp Business API documentation:
- https://developers.facebook.com/docs/whatsapp/cloud-api
