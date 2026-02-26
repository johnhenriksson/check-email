# check-email

# 📧 Email Verification Script

A Python-based email verification tool that validates email addresses using SMTP verification. This script checks email syntax, verifies domain MX records, and performs SMTP handshake to validate if email addresses are deliverable.

## 🌟 Features

- ✅ **Syntax Validation** - Validates email format using regex
- 🔍 **DNS MX Record Lookup** - Verifies domain has valid mail servers
- 📬 **SMTP Verification** - Performs actual SMTP handshake to verify deliverability
- 🧹 **Auto-Cleaning** - Automatically removes blank lines from input file
- 📊 **Batch Processing** - Process multiple emails from a text file
- 📈 **Progress Tracking** - Real-time progress display with counters
- 💾 **Clean Output** - Exports only verified valid emails
- ⏱️ **Timeout Protection** - 10-second timeout per email to prevent hanging
- 🎨 **Visual Feedback** - Emoji-enhanced output for better readability

## 📋 Requirements

- Python 3.6+
- dnspython library

## 🚀 Installation

### 1. Clone the repository

```
git clone https://github.com/johnhenriksson/check-email
cd email-verification
```

### 2. Install dependencies

```
pip install dnspython
```

Or using requirements.txt:

```
pip install -r requirements.txt
```

## 💻 Usage

### Method 1: Command Line Arguments (Recommended)

```
python check-email.py emails.txt valid_emails.txt
```

### Method 2: Interactive Mode
```
python check-email.py
```

Then enter file paths when prompted:

```
Enter input file path (e.g., emails.txt): emails.txt
Enter output file path (e.g., valid_emails.txt): valid_emails.txt
```

## 📁 Input File Format

Create a text file with one email address per line. See `emails.example.txt` for reference.

**Example (`emails.txt`):**

```
john.doe@example.com
jane.smith@company.org
user@domain.net

invalid@email
test@nonexistentdomain123456.com
```

**Note:** Blank lines are automatically removed during processing.

## 📤 Output

The script generates a clean output file containing only verified valid emails:

**Example (`valid_emails.txt`):**

```
john.doe@example.com
jane.smith@company.org
user@domain.net
```

## 📺 Example Output
```

🧹 Cleaned input file: Removed 2 blank row(s)

📧 Processing 5 email(s)...

[1/5] Checking: john.doe@example.com
  ✅ Success - valid email

[2/5] Checking: jane.smith@company.org
  ✅ Success - valid email

[3/5] Checking: user@domain.net
  ✅ Success - valid email

[4/5] Checking: invalid@email
  ⚠️  Bad syntax - skipped

[5/5] Checking: test@nonexistentdomain123456.com
  ❌ Error verifying test@nonexistentdomain123456.com: [Errno 8] nodename nor servname provided, or not known

==================================================
✨ Processing Complete!
📊 Total processed: 5
✅ Valid emails: 3
❌ Invalid emails: 2
💾 Valid emails saved to: valid_emails.txt
==================================================
```

## 🔧 How It Works

1. **File Cleaning** - Removes blank lines from input file
2. **Syntax Validation** - Checks email format using regex pattern
3. **DNS Lookup** - Queries MX records for the email domain
4. **SMTP Verification** - Connects to mail server and verifies recipient
5. **Result Export** - Saves only valid emails to output file

## ⚠️ Important Limitations

### SMTP Verification Limitations

- **Catch-All Domains**: Some mail servers accept all emails during SMTP check but bounce them later
- **Greylisting**: Temporary accepts that may reject on actual delivery
- **Privacy Protection**: Many organizations hide mailbox existence to prevent email harvesting
- **Rate Limiting**: Some servers may block or throttle verification attempts

### What This Script Can Detect

- ✅ Invalid email syntax
- ✅ Non-existent domains
- ✅ Domains without MX records
- ✅ Obviously invalid addresses

### What This Script Cannot Reliably Detect

- ❌ Non-existent mailboxes on catch-all domains
- ❌ Full mailboxes
- ❌ Disabled accounts
- ❌ Spam filters that may block your messages
1
### Example of Limitation

An email like `email@example.com` may pass verification but still bounce with:

```
550 5.1.10 RESOLVER.ADR.RecipientNotFound; Recipient not found
```

This happens because the domain uses catch-all configuration for privacy.

## 🛡️ Best Practices

1. **Test with small batches** first to avoid being flagged as spam
2. **Use a valid fromAddress** in the script (line 6)
3. **Respect rate limits** - add delays for large lists if needed
4. **Verify results** - Consider using professional email verification services for critical campaigns
5. **Keep lists private** - Never commit actual email lists to version control

## 🔐 Privacy & Security

- Email lists are excluded from git via `.gitignore`
- Only `emails.example.txt` is committed to the repository
- Never share or commit files containing real email addresses

## 🐛 Troubleshooting

### "No module named 'dns'"

```
pip install dnspython
```

### "Connection timeout" errors

- Check your internet connection
- Some networks block SMTP ports (25, 587)
- Try from a different network or use a VPN

### "Permission denied" errors

- Ensure you have write permissions in the directory
- Check file isn't open in another program

### Too many errors

- Verify your input file format
- Check if your IP is rate-limited
- Consider adding delays between checks

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 🙏 Acknowledgments

- Built with Python's `smtplib` and `dnspython`
- Inspired by the need for simple, reliable email verification

## ⚡ Quick Start


# Clone and setup
```
git clone https://github.com/johnhenriksson/check-email
cd email-verification
pip install -r requirements.txt
```
# Create your email list
```
cp emails.example.txt emails.txt
```
# Edit emails.txt with your email addresses

# Run verification
```
python check-email.py emails.txt valid_emails.txt
```

# Check results
```
cat valid_emails.txt
```


## 📞 Support

If you encounter any issues or have questions:

- Open an issue on GitHub
- Check existing issues for solutions
- Review the troubleshooting section above

---

**⚠️ Disclaimer:** This tool is for legitimate email verification purposes only. Always comply with anti-spam laws and respect privacy regulations when collecting and verifying email addresses.

Happy verifying! 🎉📧