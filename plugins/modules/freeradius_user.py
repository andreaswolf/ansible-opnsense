#!/usr/bin/python
# -*- coding: utf-8 -*-

# Copyright: (C) 2025, AnsibleGuy <guy@ansibleguy.net>
# GNU General Public License v3.0+ (see https://www.gnu.org/licenses/gpl-3.0.txt)

# see: https://docs.opnsense.org/development/api/plugins/freeradius.html

from ansible.module_utils.basic import AnsibleModule

from ansible_collections.ansibleguy.opnsense.plugins.module_utils.base.handler import \
    module_dependency_error, MODULE_EXCEPTIONS

try:
    from ansible_collections.ansibleguy.opnsense.plugins.module_utils.helper.wrapper import module_wrapper
    from ansible_collections.ansibleguy.opnsense.plugins.module_utils.defaults.main import \
        OPN_MOD_ARGS, STATE_MOD_ARG, RELOAD_MOD_ARG
    from ansible_collections.ansibleguy.opnsense.plugins.module_utils.main.freeradius_user import \
        User

except MODULE_EXCEPTIONS:
    module_dependency_error()


# DOCUMENTATION = 'https://opnsense.ansibleguy.net/modules/freeradius.html'
# EXAMPLES = 'https://opnsense.ansibleguy.net/modules/freeradius.html'
# TODO check if this works/this section is used in any automation


def run_module():
    module_args = dict(
        name=dict(type='str', required=True, aliases=['username']),
        password=dict(type='str', required=False),
        password_encryption=dict(
            type='str', required=False, default='Cleartext-Password',
            description='Sets the type of the password',
            choices=[
                'Cleartext-Password',
                'NT-Password'
            ],
        ),
        description=dict(
            type='str', required=False,
        ),
        ip=dict(type='str', required=False, aliases=['ip_address', 'ip4', 'ip4_address']),
        ip6=dict(type='str', required=False, aliases=['ip6_address']),
        subnet=dict(type='str', required=False, aliases=['subnet_mask', 'netmask']),
        route=dict(
            type='list', elements='str', required=False, default=[],
            aliases=['routes'],
            description='A list of routes that are pushed to the client via DHCP'
        ),
        vlan=dict(
            type='int', required=False,
            description='The general Time To Live for this zone'
        ),
        **STATE_MOD_ARG,
        **OPN_MOD_ARGS,
        **RELOAD_MOD_ARG,
    )

    result = dict(
        changed=False,
        diff={
            'before': {},
            'after': {},
        }
    )

    module = AnsibleModule(
        argument_spec=module_args,
        supports_check_mode=True,
    )

    module_wrapper(User(module=module, result=result))
    module.exit_json(**result)


def main():
    run_module()


if __name__ == '__main__':
    main()
