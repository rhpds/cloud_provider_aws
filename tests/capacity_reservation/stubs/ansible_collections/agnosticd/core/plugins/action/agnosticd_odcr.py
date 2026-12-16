"""Test stub for agnosticd.core.agnosticd_odcr.

Capacity is described by the `fake_odcr_capacity` variable: a dict
{region: [instance types with capacity]}. Like the real plugin, regions are
tried in order and the first region that has every requested instance type
wins. Every call is appended to `fake_odcr_calls_file`, one line each.
"""
from __future__ import absolute_import, division, print_function

__metaclass__ = type

from ansible.plugins.action import ActionBase


class ActionModule(ActionBase):
    def run(self, tmp=None, task_vars=None):
        result = super(ActionModule, self).run(tmp, task_vars)
        args = self._task.args
        task_vars = task_vars or {}
        capacity = self._templar.template(task_vars.get('fake_odcr_capacity', {}))
        calls_file = self._templar.template(task_vars.get('fake_odcr_calls_file'))

        wanted = sorted({
            r['instance_type']
            for group in args.get('reservations', {}).values()
            for r in group
        })
        if calls_file:
            with open(calls_file, 'a') as fh:
                fh.write(','.join(wanted) + '\n')

        if args.get('state') == 'absent':
            return result

        if capacity.get('__error__'):
            result['failed'] = True
            result['region'] = args['regions'][0]
            result['error'] = capacity['__error__']
            return result

        for region in args['regions']:
            if all(t in capacity.get(region, []) for t in wanted):
                result['region'] = region
                result['reservations'] = {
                    k: {'availability_zone': region + 'a'}
                    for k in args['reservations']
                }
                return result

        result['reservations'] = {}
        result['failed'] = True
        result['error'] = 'Reservations could not be created.'
        return result
