import os
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build

# Strictly restrict the agent to read-only access
SCOPES = ['https://www.googleapis.com/auth/gmail.readonly']

def get_gmail_service():
    """Handle OAuth 2.0 authentication and return the Gmail API service."""
    creds = None
    if os.path.exists('token.json'):
        creds = Credentials.from_authorized_user_file('token.json', SCOPES)
        
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file('client_secret.json', SCOPES)
            creds = flow.run_local_server(port=0)
            
        with open('token.json', 'w') as token:
            token.write(creds.to_json())
            
    return build('gmail', 'v1', credentials=creds)

def get_recent_emails() -> str:
    """Retrieve the sender, subject, and snippet of recent unread emails."""
    try:
        service = get_gmail_service()
        # Search exclusively for unread messages
        results = service.users().messages().list(userId='me', q="is:unread", maxResults=5).execute()
        messages = results.get('messages', [])
        
        if not messages:
            return "No new unread messages found."
            
        email_data = []
        for msg in messages:
            msg_full = service.users().messages().get(userId='me', id=msg['id'], format='metadata').execute()
            snippet = msg_full.get('snippet', '')
            
            headers = msg_full.get('payload', {}).get('headers', [])
            subject = next((h['value'] for h in headers if h['name'].lower() == 'subject'), 'No Subject')
            sender = next((h['value'] for h in headers if h['name'].lower() == 'from'), 'Unknown Sender')
            
            email_data.append(f"From: {sender}\nSubject: {subject}\nSnippet: {snippet}\n---")
            
        return "\n".join(email_data)
    except Exception as e:
        return f"Error retrieving emails: {e}"




