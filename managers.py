from models import Ticket

class TicketManager:
    def __init__(self,tickets):
        
        self.tickets = self.create_ticket_objects(tickets)
    
    def create_ticket_objects(self,ticket_data):
        
        new_tickets = []

        for ticket in ticket_data:
            new_ticket_object = Ticket(ticket.get('ticket_id'),ticket.get('customer'),ticket.get('severity'), ticket.get('status'), ticket.get('issue'), ticket.get('created_days_ago') )
            new_tickets.append(new_ticket_object)

        return new_tickets
    
    def generate_all_summaries(self):
        
        summaries = []

        for ticket in self.tickets:
            
            summary = ticket.generate_summary()
            summaries.append(summary)

        return summaries
    
    def get_urgent_tickets(self):

        urgent_tickets = []

        for ticket in self.tickets:
            if ticket.is_urgent():
                urgent_tickets.append(ticket.generate_summary())

        return urgent_tickets
    
    def get_stale_tickets(self):

        stale_tickets = []

        for ticket in self.tickets:

            if ticket.is_stale():
                stale_tickets.append(ticket.generate_summary())
        
        return stale_tickets
    
    def generate_customer_updates(self):

        customer_updates = []

        for ticket in self.tickets:

            customer_updates.append(ticket.generate_customer_update())

        return customer_updates
    
    def generate_ticket_health_report(self):

        count_total_tickets = len(self.tickets)
        count_urgent_tickets = len (self.get_urgent_tickets())
        count_stale_tickets = len(self.get_stale_tickets())
        count_open_tickets= 0
        count_closed_tickets= 0
        
        for ticket in self.tickets:
            if ticket.status == 'Open':
                count_open_tickets = count_open_tickets + 1

        for ticket in self.tickets:
            if ticket.status == 'Closed':
                count_closed_tickets = count_closed_tickets + 1
        
        ticket_health_report = {'total_tickets':count_total_tickets , 'urgent_tickets':count_urgent_tickets, 'stale_tickets': count_stale_tickets, 'open_tickets': count_open_tickets, 'closed_tickets': count_closed_tickets}

        return ticket_health_report

            

    
    

    


