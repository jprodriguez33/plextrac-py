#!/usr/sbin/python

import requests
import json

from authentication import Authenticate
from clients import Client
from filters import Filter
from sorts import Sort
from pages import Page

class Report:

    def __init__(self, bearer, orgname):
        self.bearer = bearer
        self.orgname = orgname
    
    def list_all_client_reports(self, client_id):
        url = f"https://{self.orgname}.plextrac.com/api/v1/client/{client_id}/reports"
        headers = {"Content-Type": "application/json", "Authorization": f"Bearer {self.bearer}"}
        data = {}
        r = requests.get(url=url, headers=headers, data=data)
        return json.loads(r.text)

    def list_client_report(self, client_id, report_id):
        pass

    def search_client_report(self, client_id, sort=Sort(), page=Page(), filters=Filter()):
        url = f"https://example.plextrac.com/api/v2/reports"

    

def main():
    auth = Authenticate()
    client = Client(auth.bearer, auth.orgname)
    filters = Filter({"by": "name", "value": "FY27"})
    client.search_clients(filters=filters)
    client_id = client.client_id
    report = Report(auth.bearer, auth.orgname)
    r = report.list_all_client_reports(client_id)

    for i in r:
        print(i)

#    complete = 0
#    notcomplete = 0
#
#    for i in r:
#        name = i["data"][1]
#        status = i["data"][10]
#
#        if "complete" in status:
#            complete += 1
#        else:
#            notcomplete += 1
#    
#    print(f"Completion: {round((float(complete) / float(complete + notcomplete)) * 100, 2)}%")

if __name__=='__main__':
    main()
