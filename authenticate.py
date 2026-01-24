#!/usr/sbin/python

import getpass
import json

import requests


class Authentication:

    def __init__(self, username, password, mfa, orgname):
        self.username = username
        self.password = password
        self.mfa = mfa
        self.orgname = orgname

    def authenticate_user(self):

        url = f"https://{self.orgname}.plextrac.com/api/v1/authenticate"
        auth_params = {"username": self.username, "password": self.password}
        r = requests.post(url=url, data=auth_params)
        r = json.loads(r.text)
        if r["status"] == "success":
            return r
        else:
            return 0

    def mfa_authenticate(self, code):

        url = f"https://{self.orgname}.plextrac.com/api/v1/authenticate/mfa"
        mfa_params = {"code": code, "token": self.mfa}
        r = requests.post(url=url, data=mfa_params)
        r = json.loads(r.text)
        if r["status"] == "success":
            return r
        else:
            return 0

    def get_code(self, j):
        return j["code"]

    def get_bearer(self, j):
        return j["token"]

    def Auth(self):
        r = self.authenticate_user()
        m = self.mfa_authenticate(self.get_code(r))
        t = self.get_bearer(m)
        return t


def main():
    uname = input("Username: ")
    pword = getpass.getpass("Password: ")
    mfat = input("MFA: ")

    auth = Authentication(uname, pword, mfat, "wellstar")
    bearer = auth.Auth()
    print(bearer)


if __name__ == "__main__":
    main()
