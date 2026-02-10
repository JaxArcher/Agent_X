
from src.axc_naming_enforcer import AXCNamingEnforcer
from unittest.mock import MagicMock

def test():
    print("Testing Naming Enforcer Logic")
    
    # Mock memory
    memory = MagicMock()
    conventions = [
        {'element_type': 'module', 'pattern': 'test_project_{feature}.py'},
        {'element_type': 'class', 'pattern': 'TEST_PROJECT{Feature}'}
    ]
    memory.get_naming_conventions.return_value = conventions
    
    enforcer = AXCNamingEnforcer(memory)
    pid = 1
    
    # Module
    name = "test_project_login.py"
    valid, msg, sugg = enforcer.validate_module_name(name, pid)
    print(f"Module '{name}': valid={valid}, msg='{msg}', sugg='{sugg}'")
    
    name = "login.py"
    valid, msg, sugg = enforcer.validate_module_name(name, pid)
    print(f"Module '{name}': valid={valid}, msg='{msg}', sugg='{sugg}'")
    
    # Class
    name = "TEST_PROJECTLogin"
    valid, msg, sugg = enforcer.validate_class_name(name, pid)
    print(f"Class '{name}': valid={valid}, msg='{msg}', sugg='{sugg}'")
    
    name = "LoginHandler"
    valid, msg, sugg = enforcer.validate_class_name(name, pid)
    print(f"Class '{name}': valid={valid}, msg='{msg}', sugg='{sugg}'")

if __name__ == "__main__":
    test()
