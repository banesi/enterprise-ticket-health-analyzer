

class Ticket:
    def __init__(self,ticket_id, customer, severity, status, issue, created_days_ago):
        self.ticket_id = ticket_id
        self.customer = customer
        self.severity = severity
        self.status = status
        self.issue = issue
        self.created_days_ago = created_days_ago
    
    def is_urgent(self):
        if self.severity == 'P1':
            return True
        else:
            return False
        
    def is_stale(self):
        if self.created_days_ago > 3 and self.status != 'Closed':
            return True
        else:
            return False
        
    def generate_summary(self):
        return f"""{self.ticket_id} - {self.customer} - {self.severity} - {self.status} -{self.issue} """
    
    def generate_customer_update(self):
        return (

            f"""Dear {self.customer},

            We are currently reviewing your ticket {self.ticket_id} regarding {self.issue}.

            Current status: {self.status}

            Regards,
            Support Team"""
        )