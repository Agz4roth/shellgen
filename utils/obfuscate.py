# main/utils/obfuscate.py
import random
import string
import base64

def obfuscate_shell(shell, lang="generic"):
    """
    Routes the shell to a language-specific obfuscator.
    """
    obfuscators = {
        "powershell": obfuscate_powershell,
        "python": obfuscate_python,
        "bash": obfuscate_bash
    }
    obfuscator_func = obfuscators.get(lang, generic_obfuscation)
    return obfuscator_func(shell)

def obfuscate_powershell(shell):
    """Obfuscates PowerShell commands using its native -EncodedCommand."""
    encoded_command = base64.b64encode(shell.encode("utf-16le")).decode()
    return f"powershell -EncodedCommand {encoded_command}"

def obfuscate_python(shell):
    """Obfuscates Python code by building the string from character codes."""
    char_codes = [f"chr({ord(c)})" for c in shell]
    return f'exec("".join([{", ".join(char_codes)}]))'

def obfuscate_bash(shell):
    """Obfuscates Bash commands by splitting it into chunks and using eval."""
    # This is a simple example; more complex methods exist.
    if "'" in shell: # Handle single quotes to avoid breaking the command
        encoded = base64.b64encode(shell.encode()).decode()
        return f"echo {encoded} | base64 -d | bash"
    
    chunks = [shell[i:i+4] for i in range(0, len(shell), 4)]
    joined = "'$'".join([f"'{chunk}'" for chunk in chunks])
    return f"eval $(echo {joined})"

def generic_obfuscation(shell):
    """A very basic obfuscator that adds random comments and whitespace."""
    words = shell.split()
    obfuscated = []
    for word in words:
        obfuscated.append(word)
        if random.random() > 0.7:
            obfuscated.append(f"# {random_comment()}")
        if random.random() > 0.5:
            obfuscated.append(random_whitespace())
    return ' '.join(obfuscated)

def random_comment():
    """Generates a random string for comments."""
    samples = ["comment", "debug", "temp", "note", "fix"]
    return random.choice(samples) + ''.join(random.choices(string.ascii_lowercase, k=random.randint(2, 5)))

def random_whitespace():
    """Returns random whitespace characters."""
    return random.choice([' ', '  ', '\t'])