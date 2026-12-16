"""Test stub for the agnosticd.core.agnosticd_user_data lookup."""
from __future__ import absolute_import, division, print_function

__metaclass__ = type

import os

import yaml
from ansible.plugins.lookup import LookupBase


class LookupModule(LookupBase):
    def run(self, terms, variables=None, **kwargs):
        path = os.path.join(variables['output_dir'], 'provision-user-data.yaml')
        data = {}
        if os.path.exists(path):
            with open(path) as fh:
                data = yaml.safe_load(fh) or {}
        return [data.get(term) for term in terms]
