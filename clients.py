#!/usr/sbin/python

import requests
import json

from authentication import Authenticate
from filters import Filter
from pages import Page
from sorts import Sort
       

class Client:

    def __init__(self, bearer, orgname):
        self.bearer = bearer
        self.orgname = orgname
        
    def list_clients(self):
        url = f'https://{self.orgname}.plextrac.com/api/v1/client/list'
        headers = {"Authorization": f"Bearer {self.bearer}", "Content-Type": "application/json"}
        r = requests.get(url=url, headers=headers)
        t = json.loads(r.text)
        return t

    def search_clients(self, sort=Sort(), filters=Filter(), page=Page()):
        url = f'https://{self.orgname}.plextrac.com/api/v2/clients'
        headers = {"Authorization": f"Bearer {self.bearer}", "Content-Type": "application/json"}
        body = {"pagination": page.page, "sort": sort.sort, "filters": filters.filter}
        r = requests.post(url=url, headers=headers, json=body)
        t = json.loads(r.text)
        if t['meta']['pagination']['total'] == 1:
            t = t["data"][0]
            self.client_id = t['client_id']
            self.cuid = t["cuid"]
            self.tenant_id = t["tenant_id"]
            self.name = t["name"]
            self.poc = t['poc']
            self.poc_email = t['poc_email']
            self.custom_field = t['custom_field']
            self.tags = t['tags']
            self.logo = t['logo']
            self.description = t['description']
            self.license_keys = t['licenseKeys']
            self.doc_type = t['doc_type']
            self.users = t['users']
            return json.loads(r.text)
        elif t['meta']['pagination']['total'] > 1:
            print("[!] Did not return single record. Only returning full response object.")
            self.client_id = None
            self.cuid = None
            self.tenant_id = None
            self.name = None
            self.poc = None
            self.poc_email = None
            self.custom_field = None
            self.tags = None
            self.logo = None
            self.description = None
            self.license_keys = None
            self.doc_type = None
            self.users = None
            return t
        else:
            print("[-] No object returned from search. Returning 0.")
            self.client_id = None
            self.cuid = None
            self.tenant_id = None
            self.name = None
            self.poc = None
            self.poc_email = None
            self.custom_field = None
            self.tags = None
            self.logo = None
            self.description = None
            self.license_keys = None
            self.doc_type = None
            self.users = None
            return 0

    def get_client(self):
        url = f'https://{self.orgname}.plextrac.com/api/v1/client/{self.client_id}'
        headers = {"Authorization": f"Bearer {self.bearer}", "Content-Type": "application/json"}
        r = requests.get(url=url, headers=headers)
        t = json.loads(r.text)
        return t

    def format_json(self, j):
        return json.dumps(j, indent=4)

    def output_json(self, j, filename):
        with open(filename, "a") as file:
            file.write(self.format_json(j))
    
    def get_client_assets(self, sort=Sort(), filters=Filter(), page=Page()):
        assets = []
        url = f'https://{self.orgname}.plextrac.com/api/v2/clients/{self.client_id}/assets'
        headers = {"Authorization": f"Bearer {self.bearer}", "Content-Type": "application/json"}
        body = {"pagination": page.page, "sort": sort.sort, "filters": filters.filter}
        r = requests.post(url=url, headers=headers, json=body)
        total = json.loads(r.text)['meta']['pagination']['total']
        start = page.page['offset']
        while start <= total:
            r = requests.post(url=url, headers=headers, json=body)
            t = json.loads(r.text)
            for i in t['data']:
                assets.append(i)

            start += page.page['limit']
            page.page['offset'] += page.page['limit']
        return assets

    def get_client_findings(self, page=Page(limit=99999, offset=50), sorts=Sort(), filters=Filter()):
        url = f"https://{self.orgname}.plextrac.com/api/v2/client/{self.client_id}/findings"
        headers = {"Content-Type": "application/json", "Authorization": f"Bearer {self.bearer}"}
        data = {"pagination": page.page, "sort": sorts.sort, "filters": filters.filter}
        r = requests.post(url=url, headers=headers, json=data)
        print(r.text)


def main():
    auth = Authenticate()
    client = Client(auth.bearer, auth.orgname)
    filter = Filter({"by": "name", "value": "FY27"})
    client.search_clients(filters=filter)
    client.get_client_findings()


if __name__=='__main__':
    main()

