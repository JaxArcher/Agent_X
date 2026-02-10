"""
Agent X Coder Naming Enforcer
Validates and enforces per-project naming conventions
"""

import re
from typing import Dict, List, Tuple, Optional

class AXCNamingEnforcer:
    """
    Enforces naming conventions for projects
    Each project has its own conventions (e.g., ai_assistant_*, tp_*, etc.)
    """
    
    def __init__(self, memory_manager):
        self.memory = memory_manager
    
    def validate_module_name(self, proposed_name: str, project_id: int) -> Tuple[bool, str, Optional[str]]:
        """
        Validate module name against project conventions
        
        Returns:
            (is_valid, error_message, suggestion)
        """
        
        conventions = self.memory.get_naming_conventions(project_id)
        module_convention = next((c for c in conventions if c['element_type'] == 'module'), None)
        
        if not module_convention:
            return (True, "", None)  # No convention defined
        
        pattern = module_convention['pattern']
        
        # Convert pattern to regex
        # e.g., "ai_assistant_{feature}.py" -> "^ai_assistant_[a-z_]+\.py$"
        # This is a simplified regex conversion, might need robustness
        regex_pattern = pattern.replace('{feature}', '[a-z_]+').replace('{', '').replace('}', '')
        regex_pattern = '^' + regex_pattern.replace('.', r'\.') + '$'
        
        if not re.match(regex_pattern, proposed_name):
            suggestion = self._suggest_module_name(proposed_name, pattern)
            return (
                False,
                f"Module name must match pattern: {pattern}",
                suggestion
            )
        
        return (True, "", None)
    
    def validate_class_name(self, proposed_name: str, project_id: int) -> Tuple[bool, str, Optional[str]]:
        """Validate class name"""
        
        conventions = self.memory.get_naming_conventions(project_id)
        class_convention = next((c for c in conventions if c['element_type'] == 'class'), None)
        
        if not class_convention:
            return (True, "", None)
        
        pattern = class_convention['pattern']
        
        # e.g., "AIAssistant{Feature}" -> "^AIAssistant[A-Z][a-zA-Z]+$"
        regex_pattern = pattern.replace('{Feature}', '[A-Z][a-zA-Z]+').replace('{', '').replace('}', '')
        regex_pattern = '^' + regex_pattern + '$'
        
        if not re.match(regex_pattern, proposed_name):
            suggestion = self._suggest_class_name(proposed_name, pattern)
            return (
                False,
                f"Class name must match pattern: {pattern}",
                suggestion
            )
        
        return (True, "", None)
    
    def validate_function_name(self, proposed_name: str, project_id: int) -> Tuple[bool, str, Optional[str]]:
        """Validate function name"""
        
        conventions = self.memory.get_naming_conventions(project_id)
        function_convention = next((c for c in conventions if c['element_type'] == 'function'), None)
        
        if not function_convention:
            return (True, "", None)
        
        pattern = function_convention['pattern']
        
        # e.g., "aa_{action}_{object}()" -> "^aa_[a-z_]+$"
        # Handle () suffix in pattern if present
        pattern_clean = pattern.replace('()', '')
        
        regex_pattern = pattern_clean.replace('{action}', '[a-z]+').replace('{object}', '[a-z]+')
        regex_pattern = regex_pattern.replace('{', '').replace('}', '')
        # Allow underscores generic match if specific placeholders didn't cover it?
        # Better to rely on what user provided.
        regex_pattern = '^' + regex_pattern + '$'
        
        if not re.match(regex_pattern, proposed_name):
            suggestion = self._suggest_function_name(proposed_name, pattern)
            return (
                False,
                f"Function name must match pattern: {pattern}",
                suggestion
            )
        
        return (True, "", None)
    
    def _suggest_module_name(self, raw_name: str, pattern: str) -> str:
        """Generate valid module name suggestion"""
        
        # Extract prefix from pattern
        # e.g., "ai_assistant_{feature}.py" -> "ai_assistant_"
        prefix_part = pattern.split('{')[0]
        suffix_part = pattern.split('}')[-1] if '}' in pattern else ''
        
        # Clean raw name
        # Remove suffix if present in raw name
        clean_name = raw_name
        if suffix_part and clean_name.endswith(suffix_part):
            clean_name = clean_name[:-len(suffix_part)]
            
        clean_name = re.sub(r'[^a-z0-9]', '_', clean_name.lower())
        
        # If name already has prefix, use as-is (but cleaned)
        if clean_name.startswith(prefix_part):
            base = clean_name
        else:
            base = f"{prefix_part}{clean_name}"
            
        return f"{base}{suffix_part}"
    
    def _suggest_class_name(self, raw_name: str, pattern: str) -> str:
        """Generate valid class name suggestion"""
        
        # Extract prefix from pattern
        prefix = pattern.split('{')[0]
        
        # Clean raw name to CamelCase, preserving existing casing where possible
        # Split by non-alphanumeric
        words = re.split(r'[^a-zA-Z0-9]', raw_name)
        # Capitalize first letter of each word, but don't lower the rest
        clean_words = []
        for word in words:
            if word:
                # Ensure first char is upper, keep rest as is
                clean_words.append(word[0].upper() + word[1:])
        
        clean_name = ''.join(clean_words)
        
        # If name already has prefix (case sensitive check), use as-is
        if clean_name.startswith(prefix):
             return clean_name
        
        # Otherwise add prefix
        return f"{prefix}{clean_name}"
    
    def _suggest_function_name(self, raw_name: str, pattern: str) -> str:
        """Generate valid function name suggestion"""
        
        # Extract prefix from pattern
        prefix = pattern.split('{')[0].replace('()', '')
        
        # Clean raw name
        clean_name = re.sub(r'[^a-z0-9]', '_', raw_name.lower())
        
        # If name already has prefix, use as-is
        if clean_name.startswith(prefix):
            return clean_name
        
        # Otherwise add prefix
        return f"{prefix}{clean_name}"
    
    def check_name_conflict(self, name: str, name_type: str, project_id: int) -> bool:
        """
        Check if name conflicts with existing components
        
        Args:
            name: Proposed name
            name_type: 'module', 'class', 'function'
            project_id: Project ID
            
        Returns:
            True if conflict exists
        """
        
        components = self.memory.get_project_components(project_id)
        
        if name_type == 'module':
            return any(comp['module_path'].endswith(name) for comp in components)
        elif name_type == 'class':
            return any(comp['class_name'] == name for comp in components)
        elif name_type == 'function':
             return any(comp['component_name'] == name for comp in components) # simplistic check
        
        return False
