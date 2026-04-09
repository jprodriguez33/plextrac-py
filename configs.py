#!/usr/sbin/python

import yaml
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo


class Configuration:

    def __init__(self, filepath="./config/config.yaml"):
        self.filepath = filepath
        c = self._load_configs()
        self._configure(c)

    def _load_configs(self):
        with open(self.filepath, "r") as file:
            config_data = yaml.safe_load(file)
        return config_data

    def _configure(self, s):
        self.orgname = s['orgname']
        self.store_bearer = s['store_bearer']
        self.auth_filename = s['auth_filename']
        self.timezone = s['timezone']

        if self.store_bearer == True:
            a = self._import_auth(self.auth_filename)
            self.current_bearer = a['current_bearer']
            self.last_stored_datetime = a['last_stored_datetime']

    def print_configs(self):
        print(self.orgname)
        print(self.store_bearer)
        print(self.auth_filename)
        print(self.timezone)
        print(self.current_bearer)
        print(self.last_stored_datetime)

    def _new_datetime(self):
        return datetime.now(ZoneInfo(self.timezone))
    
    def _import_auth(self, auth_filename):
        with open(auth_filename, "r") as file:
            config_data = yaml.safe_load(file)
        return config_data

    def check_fourteen_minutes(self, previous_time):
        minus_fifteen = self._new_datetime() - timedelta(minutes=14)
        if previous_time != None:
            # Ensure previous_time is timezone-aware
            if previous_time.tzinfo is None:
                previous_time = previous_time.replace(tzinfo=ZoneInfo(self.timezone))
            if previous_time <= minus_fifteen:
                return True
            else:
                return False

    def write_bearer(self, bearer):
        with open(self.auth_filename, 'w') as file:
            data = {"current_bearer": bearer, "last_stored_datetime": datetime.now(ZoneInfo(self.timezone))}
            yaml.safe_dump(data, file)

def main():
    config = Configuration()
    print(str(config.check_fourteen_minutes(config.last_stored_datetime)))
    

if __name__=='__main__':
    main()


