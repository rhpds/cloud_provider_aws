"""Test stub for agnosticd.core.agnosticd_user_info.

Merges `data` into <output_dir>/provision-user-data.yaml.
"""
from __future__ import absolute_import, division, print_function

__metaclass__ = type

import json
import os

import yaml
from ansible.plugins.action import ActionBase


class ActionModule(ActionBase):
    def run(self, tmp=None, task_vars=None):
        result = super(ActionModule, self).run(tmp, task_vars)
        path = os.path.join(task_vars['output_dir'], 'provision-user-data.yaml')
        data = {}
        if os.path.exists(path):
            with open(path) as fh:
                data = yaml.safe_load(fh) or {}
        data.update(json.loads(json.dumps(self._task.args.get('data', {}), default=str)))
        with open(path, 'w') as fh:
            yaml.safe_dump(data, fh)
        result['changed'] = True
        return result
