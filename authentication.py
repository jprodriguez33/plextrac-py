#!/usr/sbin/python

import getpass
import json
import sys
from configs import Configuration

import requests

## implement YAML based configuration management for things like orgname, etc.
## one for default, another for local implementation.

## implement error checking and create Error Objects.

class Authenticate:

    def __init__(self):
        # load configuration file
        self.config = Configuration()

        # set orgname from configuration.
        self.orgname = self.config.orgname

        # check if the store_bearer configuration is set to true.
        if self.config.store_bearer:
            # check to see if current bearer is empty.
            if self.config.current_bearer != None:
                # if the last set time is less than 14 minutes, we will use the currently stored bearer token as it should be valid...
                if not self.config.check_fourteen_minutes(self.config.last_stored_datetime):
                    self.bearer = self.config.current_bearer
                # otherwise we will attempt to refresh the token with the current bearer token.
                else:
                    try:
                        self.bearer = self.refresh(self.config.current_bearer)
                        self.config.write_bearer(self.bearer)
                    except:
                        # if it wont refresh and errors, we will instead just prompt for credentials.
                        self.capture_auth()
                        self.bearer = self.auth()
                        self.config.write_bearer(self.bearer)
            else:
                self.capture_auth()
                self.bearer = self.auth()
                self.config.write_bearer(self.bearer)
        else:
            # normal authentication, every time, since we choose not to store bearer info.
            self.capture_auth()
            self.bearer = self.auth()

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
        ## need to check if MFA is even required for tenant, implement if else.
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
    auth = Authenticate()
    print(auth.bearer)

if __name__ == "__main__":
    main()
