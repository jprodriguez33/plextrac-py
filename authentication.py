#!/usr/sbin/python

import getpass
import json
import sys

import requests


class Authenticate:

    def __init__(self, orgname):
        self.orgname = orgname

    def _authenticate_user(self):

        url = f"https://{self.orgname}.plextrac.com/api/v1/authenticate"
        auth_params = {"username": self.username, "password": self.password}
        r = requests.post(url=url, data=auth_params)
        r = json.loads(r.text)
        if r["status"] == "success":
            return r
        else:
            print("user authentication unsuccessful, exiting...")
            sys.exit(1)

    def _mfa_authenticate(self, code):

        url = f"https://{self.orgname}.plextrac.com/api/v1/authenticate/mfa"
        mfa_params = {"code": code, "token": self.mfa}
        r = requests.post(url=url, data=mfa_params)
        r = json.loads(r.text)
        if r["status"] == "success":
            return r
        else:
            print("mfa authentication unsuccessful, exiting...")
            sys.exit(1)

    def _get_code(self, j):
        return j["code"]

    def _get_bearer(self, j):
        return j["token"]

    def capture_auth(self):
        self.username = input("Username: ")
        self.password = getpass.getpass("Password: ")
        self.mfa = input("MFA: ")

    def auth(self):
        r = self._authenticate_user()
        m = self._mfa_authenticate(self._get_code(r))
        t = self._get_bearer(m)
        return t

    def refresh(self, bearer):
        url = f"https://{self.orgname}.plextrac.com/api/v1/token/refresh"
        headers = {"Authorization":f"Bearer {bearer}"}
        r = requests.put(url=url, headers=headers)
        j = json.loads(r.text)
        t = self._get_bearer(j)
        return t


def main():
    auth = Authenticate("wellstar")
    auth.capture_auth()
    print("Getting bearer token...")
    bearer = auth.auth()
    print(bearer)
    print("Refreshing token...")
    bearer = auth.refresh(bearer)
    print(bearer)


if __name__ == "__main__":
    main()
