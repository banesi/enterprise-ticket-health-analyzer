from file_handler import Files
from managers import TicketManager

def main():
    ticket_health_reports = Files("data/tickets.json","outputs/ticket_health_report.json")
    urgent_tickets = Files('data/tickets.json','outputs/urgent_tickets.json')
    customer_updates = Files ('data/tickets.json', 'outputs/customer_updates.json')

    data_file=ticket_health_reports.load_from_json()
    managers= TicketManager(data_file)

    ticket_health_summarise = managers.generate_ticket_health_report()
    urgent_tickets_report = managers.get_urgent_tickets()
    customer_update_list = managers.generate_customer_updates()

    ticket_health_reports.dump_to_json(ticket_health_summarise)
    urgent_tickets.dump_to_json(urgent_tickets_report)
    customer_updates.dump_to_json(customer_update_list)

if __name__=='__main__':
    main()
    


