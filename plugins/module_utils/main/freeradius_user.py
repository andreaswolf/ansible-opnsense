from ansible.module_utils.basic import AnsibleModule

from ansible_collections.oxlorg.opnsense.plugins.module_utils.base.api import \
    Session
from ansible_collections.oxlorg.opnsense.plugins.module_utils.helper.main import \
    is_unset
from ansible_collections.oxlorg.opnsense.plugins.module_utils.helper.translate import \
    get_selected
from ansible_collections.oxlorg.opnsense.plugins.module_utils.helper.validate import \
    validate_int_fields, is_ip
from ansible_collections.oxlorg.opnsense.plugins.module_utils.base.module import BaseModule


class User(BaseModule):
    FIELD_ID = 'name'
    CMDS = {
        'add': 'addUser',
        'del': 'delUser',
        'set': 'setUser',
        'search': 'get',
        'toggle': 'toggleUser',
    }
    API_KEY_PATH = 'user.users.user'
    API_MOD = 'freeradius'
    API_CONT = 'user'
    API_CONT_REL = 'service'
    FIELDS_CHANGE = [
        'password', 'password_encryption', 'description', 'ip', 'ip6', 'subnet', 'route', 'vlan',
    ]
    FIELDS_ALL = ['enabled', FIELD_ID]
    FIELDS_ALL.extend(FIELDS_CHANGE)
    FIELDS_TRANSLATE = {
        'name': 'username',
        'password_encryption': 'passwordencryption',
    }
    FIELDS_TYPING = {
        'bool': ['enabled'],
        'list': ['route'],
        'select': ['password_encryption'],
    }
    INT_VALIDATIONS = {
        'vlan': {'min': 1, 'max': 4096},
    }
    EXIST_ATTR = 'user'

    def __init__(self, module: AnsibleModule, result: dict, session: Session = None):
        BaseModule.__init__(self=self, m=module, r=result, s=session)
        self.user = {}
        self.existing_routes = None

    def check(self) -> None:
        if self.p['state'] == 'present':
            validate_int_fields(module=self.m, data=self.p, field_minmax=self.INT_VALIDATIONS)

            for field in ['ip', 'ip6']:
                ip = self.p[field]
                if ip is not None and not is_ip(ip, ignore_empty=True):
                    self.m.fail_json(
                        f"It seems you provided an invalid IP address as '{field}': '{is_ip}'"
                    )

        self.find(match_fields=[self.FIELD_ID])

        if self.p['state'] == 'present':
            self.r['diff']['after'] = self.build_diff(data=self.p)
