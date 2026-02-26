import re
import smtplib
import dns.resolver
import sys

fromAddress = 'test@example.com'

# Fixed: Use raw string for regex
regex = r'^[_a-z0-9-]+(\.[_a-z0-9-]+)*@[a-z0-9-]+(\.[a-z0-9-]+)*(\.[a-z]{2,})$'

def validate_email_syntax(email):
    """Check if email has valid syntax"""
    return re.match(regex, email.strip())

def verify_email_smtp(email):
    """Verify email via SMTP"""
    try:
        # Get domain for DNS lookup
        splitAddress = email.split('@')
        domain = str(splitAddress[1])
        
        # MX record lookup
        records = dns.resolver.resolve(domain, 'MX')
        mxRecord = str(records[0].exchange)
        
        # SMTP lib setup
        server = smtplib.SMTP(timeout=10)
        server.set_debuglevel(0)
        
        # SMTP Conversation
        server.connect(mxRecord)
        server.helo(server.local_hostname)
        server.mail(fromAddress)
        code, message = server.rcpt(str(email))
        server.quit()
        
        # Return True if success
        return code == 250
        
    except Exception as e:
        print(f'❌ Error verifying {email}: {str(e)}')
        return False

def clean_input_file(input_file):
    """Remove blank rows from input file"""
    try:
        with open(input_file, 'r') as f:
            lines = f.readlines()
        
        # Filter out blank lines
        cleaned_lines = [line for line in lines if line.strip()]
        
        # Count removed lines
        removed_count = len(lines) - len(cleaned_lines)
        
        if removed_count > 0:
            # Write cleaned content back to file
            with open(input_file, 'w') as f:
                f.writelines(cleaned_lines)
            print(f'🧹 Cleaned input file: Removed {removed_count} blank row(s)\n')
        else:
            print(f'✨ Input file is already clean (no blank rows)\n')
        
        return len(cleaned_lines)
        
    except Exception as e:
        print(f'❌ Error cleaning file: {str(e)}')
        return 0

def process_email_file(input_file, output_file):
    """Process emails from input file and write valid ones to output file"""
    
    valid_emails = []
    invalid_emails = []
    
    try:
        # Clean the input file first
        total = clean_input_file(input_file)
        
        if total == 0:
            print('❌ No emails to process after cleaning.')
            return
        
        # Read cleaned emails
        with open(input_file, 'r') as f:
            emails = f.readlines()
        
        print(f'📧 Processing {total} email(s)...\n')
        
        for idx, email in enumerate(emails, 1):
            email = email.strip()
            
            if not email:  # Skip empty lines (shouldn't happen after cleaning)
                continue
            
            print(f'[{idx}/{total}] Checking: {email}')
            
            # Check syntax first
            if not validate_email_syntax(email):
                print(f'  ⚠️  Bad syntax - skipped\n')
                invalid_emails.append(email)
                continue
            
            # Verify via SMTP
            if verify_email_smtp(email):
                print(f'  ✅ Success - valid email\n')
                valid_emails.append(email)
            else:
                print(f'  ❌ Failed verification\n')
                invalid_emails.append(email)
        
        # Write valid emails to output file
        with open(output_file, 'w') as f:
            for email in valid_emails:
                f.write(email + '\n')
        
        # Print summary
        print('=' * 50)
        print(f'✨ Processing Complete!')
        print(f'📊 Total processed: {total}')
        print(f'✅ Valid emails: {len(valid_emails)}')
        print(f'❌ Invalid emails: {len(invalid_emails)}')
        print(f'💾 Valid emails saved to: {output_file}')
        print('=' * 50)
        
    except FileNotFoundError:
        print(f'❌ Error: Could not find file "{input_file}"')
        sys.exit(1)
    except Exception as e:
        print(f'❌ Error: {str(e)}')
        sys.exit(1)

if __name__ == '__main__':
    # Get input and output file names
    if len(sys.argv) == 3:
        input_file = sys.argv[1]
        output_file = sys.argv[2]
    else:
        input_file = input('Enter input file path (e.g., emails.txt): ')
        output_file = input('Enter output file path (e.g., valid_emails.txt): ')
    
    process_email_file(input_file, output_file)
