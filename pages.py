#!/usr/sbin/python

class Page:

    def __init__(self, offset=0, limit=25):
        self.page = {"offset": offset, "limit": limit}
