import csv

SECURITY_ISSUES = {
    "Password Reset",
    "MFA Problem",
    "Account Locked",
    "VPN Issue"
}

def suggest_resolution(issue_type):
    solutions = {
        "Password Reset": "Verify user identity and reset password",
        "WiFi Issue": "Check network connection and restart adapter",
        "Printer Issue": "Restart printer and reinstall drivers",
        "MFA Problem": "Re-register MFA device",
        "Software Install": "Verify permissions and system requirements",
        "Account Locked": "Unlock account and confirm correct credentials",
        "Email Issue": "Check Outlook sync settings and network connection",
        "VPN Issue": "Verify VPN credentials and check internet connectivity",
        "Slow System": "Check startup apps, disk usage, and run basic scans",
        "Disk Space Low": "Remove temporary files and check large folders"
    }
    return solutions.get(issue_type, "Escalate to Tier 2 Support")

def security_flag(issue_type, priority):
    """
    Returns (is_security, risk_level, security_notes)
    Keeps it realistic for Tier 1 / Tier 2 support.
    """
    is_security = issue_type in SECURITY_ISSUES

    if not is_security:
        return ("No", "Low", "")

    # Base risk from priority
    if priority == "High":
        risk = "High"
    elif priority == "Medium":
        risk = "Medium"
    else:
        risk = "Low"

    # Security notes (simple, professional)
    notes_map = {
        "Password Reset": "Verify identity; check for unusual reset requests",
        "MFA Problem": "Confirm user; review repeated failures; re-register MFA",
        "Account Locked": "Check failed login attempts; confirm user; consider escalation if suspicious",
        "VPN Issue": "Confirm user access; check location/network; escalate if repeated failures"
    }
    return ("Yes", risk, notes_map.get(issue_type, "Follow security procedure; escalate if suspicious"))

def analyze_tickets(input_file, output_file):
    priority_counts = {"High": 0, "Medium": 0, "Low": 0}
    security_counts = {"Yes": 0, "No": 0}

    with open(input_file, "r", newline="") as infile, open(output_file, "w", newline="") as outfile:
        reader = csv.DictReader(infile)

        fieldnames = [
            "ticket_id",
            "issue_type",
            "priority",
            "suggested_resolution",
            "security_related",
            "risk_level",
            "security_notes"
        ]
        writer = csv.DictWriter(outfile, fieldnames=fieldnames)
        writer.writeheader()

        for ticket in reader:
            ticket_id = ticket["ticket_id"]
            issue_type = ticket["issue_type"]
            priority = ticket["priority"]

            resolution = suggest_resolution(issue_type)
            sec_related, risk_level, sec_notes = security_flag(issue_type, priority)

            # Print output (like help desk notes)
            print(f"Ticket {ticket_id} ({priority}): {resolution} | Security: {sec_related}, Risk: {risk_level}")

            # Save report row
            writer.writerow({
                "ticket_id": ticket_id,
                "issue_type": issue_type,
                "priority": priority,
                "suggested_resolution": resolution,
                "security_related": sec_related,
                "risk_level": risk_level,
                "security_notes": sec_notes
            })

            # Counts
            if priority in priority_counts:
                priority_counts[priority] += 1
            security_counts[sec_related] += 1

    print("\nTicket Priority Summary")
    print("-----------------------")
    print(f"High Priority   : {priority_counts['High']}")
    print(f"Medium Priority : {priority_counts['Medium']}")
    print(f"Low Priority    : {priority_counts['Low']}")

    print("\nSecurity Summary")
    print("----------------")
    print(f"Security-related tickets: {security_counts['Yes']}")
    print(f"Non-security tickets    : {security_counts['No']}")

if __name__ == "__main__":
    analyze_tickets("tickets.csv", "ticket_report.csv")
