#!/usr/sbin/python

import requests
import json

from authentication import Authenticate
from clients import Client
from filters import Filter
from pages import Page
from sorts import Sort
from reports import Report

class Finding:

    def __init__(self, bearer, orgname):
        self.bearer = bearer
        self.orgname = orgname

    def get_report_findings(self, client_id, report_id, page=Page(offset=0, limit=100), sort=Sort(), filters=Filter()):
        url = f"https://{self.orgname}.plextrac.com/api/v2/clients/{client_id}/reports/{report_id}/findings"
        headers = {"Authorization": f"Bearer {self.bearer}", "Content-Type": "application/json"}
        data = {"pagination":page.page, "sort": sort.sort, "filters": filters.filter}
        r = requests.post(url=url, headers=headers, json=data)
        return json.loads(r.text)

def main():
    auth = Authenticate()
    client = Client(auth.bearer, auth.orgname)
    filter = Filter({"by": "name", "value": "FY27"})
    client.search_clients(filters=filter)
    report = Report(auth.bearer, auth.orgname)
    r = report.list_all_client_reports(client.client_id)
    for i in r:
        findings = Finding(auth.bearer, auth.orgname)
        f = findings.get_report_findings(client.client_id, i['id'])
        for j in f["data"]:
            if "exploited" in j["tags"]:
                print("yes")
    

if __name__=='__main__':
    main()

