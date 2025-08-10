# Retell AI + Twilio Outbound Calling App

A Flask web application that enables outbound calling through Twilio with Retell AI agents handling the conversations via SIP trunks.

## Features

- Make outbound calls from Twilio numbers to customers
- Bridge calls to Retell AI agents via SIP
- Web UI for call management and agent configuration
- Real-time call status monitoring
- Agent creation and management
- RESTful API endpoints

## Prerequisites

1. **Twilio Account**
   - Account SID and Auth Token
   - Twilio phone number
   - SIP trunk configured (see setup below)

2. **Retell AI Account**
   - API key
   - Agents configured for SIP endpoints

3. **Python 3.7+**

## Quick Start

1. **Clone and Setup**
   ```bash
   cd Dav2
   python setup.py
   ```

2. **Configure Environment**
   Update the `.env` file with your actual credentials:
   ```
   TWILIO_ACCOUNT_SID=your_actual_twilio_account_sid
   TWILIO_AUTH_TOKEN=your_actual_twilio_auth_token
   RETELL_API_KEY=your_actual_retell_api_key
   ```

3. **Run the Application**
   ```bash
   python app.py
   ```

4. **Access the Web Interface**
   Open http://localhost:5000 in your browser

## Twilio SIP Trunk Configuration

### Step 1: Create SIP Trunk in Twilio Console

1. Go to **Twilio Console → Elastic SIP Trunking → Create SIP Trunk**
2. Name it `Retell-Outbound`
3. In **Termination** settings:
   - **SIP URI**: `sip:AGENT_ID@sip.retellai.com`
   - Configure authentication as per Retell's requirements

### Step 2: Configure Origination (Optional)

If you need two-way communication, set up origination URIs pointing back to your webhook endpoints.

## API Endpoints

### Make Outbound Call
```
POST /api/make-call
Content-Type: application/json

{
  "customer_number": "+1234567890",
  "twilio_number": "+1987654321", 
  "agent_id": "agent_xxx"
}
```

### Get Call Status
```
GET /api/call-status/<call_sid>
```

### List Agents
```
GET /api/agents
```

### Create Agent
```
POST /api/create-agent
Content-Type: application/json

{
  "agent_name": "My Agent",
  "voice_id": "11labs-Adrian",
  "llm_id": "llm_xxx" // optional
}
```

## Call Flow

1. **User initiates call** via web UI or API
2. **Twilio dials customer** using your Twilio number
3. **Customer answers** 
4. **Call bridges to Retell** via SIP trunk (`sip:AGENT_ID@sip.retellai.com`)
5. **Retell AI agent** handles the conversation
6. **Status updates** available in real-time

## File Structure

```
Dav2/
├── app.py              # Main Flask application
├── requirements.txt    # Python dependencies
├── setup.py           # Setup script
├── .env.example       # Environment variables template
├── .env               # Your actual environment variables (created by setup)
├── templates/
│   └── index.html     # Web interface
└── README.md          # This file
```

## Troubleshooting

### Common Issues

1. **"Authentication failed"**
   - Verify your Twilio and Retell API keys are correct in `.env`

2. **"SIP endpoint not reachable"**
   - Ensure your SIP trunk is configured correctly in Twilio
   - Check that the agent ID exists in Retell

3. **"Call fails immediately"**
   - Verify phone numbers are in E.164 format (+1234567890)
   - Check Twilio account has sufficient balance

### Logs

The app logs important events to the console. Run with debug mode for detailed logs:

```bash
FLASK_DEBUG=True python app.py
```

## Security Notes

- Never commit your `.env` file to version control
- Keep your API keys secure
- Use HTTPS in production
- Consider implementing webhook signature validation for production use

## Production Deployment

For production:

1. Set `FLASK_ENV=production` in `.env`
2. Use a proper WSGI server like Gunicorn
3. Configure SSL/TLS certificates
4. Set up monitoring and logging
5. Implement rate limiting and authentication

## Support

- [Twilio Documentation](https://www.twilio.com/docs)
- [Retell AI Documentation](https://docs.retellai.com)
- [Flask Documentation](https://flask.palletsprojects.com)