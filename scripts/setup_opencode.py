import os
import json
from pathlib import Path

# Full configuration content from the README
NEW_MODELS = {
    "gemini-3-pro": {
        "name": "Gemini 3 Pro",
        "limit": {"context": 1048576, "output": 65535},
        "modalities": {"input": ["text", "image", "pdf"], "output": ["text"]},
        "variants": {
            "low": {"thinkingLevel": "low"},
            "high": {"thinkingLevel": "high"}
        }
    },
    "gemini-3-flash": {
        "name": "Gemini 3 Flash",
        "limit": {"context": 1048576, "output": 65536},
        "modalities": {"input": ["text", "image", "pdf"], "output": ["text"]},
        "variants": {
            "minimal": {"thinkingLevel": "minimal"},
            "low": {"thinkingLevel": "low"},
            "medium": {"thinkingLevel": "medium"},
            "high": {"thinkingLevel": "high"}
        }
    },
    "gemini-2.5-pro": {
        "name": "Gemini 2.5 Pro",
        "limit": {"context": 1048576, "output": 65536},
        "modalities": {"input": ["text", "image", "pdf"], "output": ["text"]}
    },
    "gemini-2.5-flash": {
        "name": "Gemini 2.5 Flash",
        "limit": {"context": 1048576, "output": 65536},
        "modalities": {"input": ["text", "image", "pdf"], "output": ["text"]}
    },
    "claude-sonnet-4-5": {
        "name": "Claude Sonnet 4.5",
        "limit": {"context": 200000, "output": 64000},
        "modalities": {"input": ["text", "image", "pdf"], "output": ["text"]}
    },
    "claude-sonnet-4-5-thinking": {
        "name": "Claude Sonnet 4.5 Thinking",
        "limit": {"context": 200000, "output": 64000},
        "modalities": {"input": ["text", "image", "pdf"], "output": ["text"]},
        "variants": {
            "low": {"thinkingConfig": {"thinkingBudget": 8192}},
            "max": {"thinkingConfig": {"thinkingBudget": 32768}}
        }
    },
    "claude-opus-4-5-thinking": {
        "name": "Claude Opus 4.5 Thinking",
        "limit": {"context": 200000, "output": 64000},
        "modalities": {"input": ["text", "image", "pdf"], "output": ["text"]},
        "variants": {
            "low": {"thinkingConfig": {"thinkingBudget": 8192}},
            "max": {"thinkingConfig": {"thinkingBudget": 32768}}
        }
    }
}

PLUGIN_NAME = "opencode-antigravity-auth@latest"
SCHEMA_URL = "https://opencode.ai/config.json"

def main():
    try:
        # Determine the user's home directory and config path
        home = Path.home()
        config_dir = home / ".config" / "opencode"
        config_file = config_dir / "opencode.json"
        
        print(f"Target Configuration File: {config_file}")
        
        # Ensure directory exists
        config_dir.mkdir(parents=True, exist_ok=True)
        
        # Read existing config or start fresh
        current_config = {}
        if config_file.exists():
            try:
                with open(config_file, 'r', encoding='utf-8') as f:
                    content = f.read().strip()
                    if content:
                        current_config = json.loads(content)
            except json.JSONDecodeError:
                print("Warning: Existing config was invalid JSON. Starting fresh.")
            except Exception as e:
                print(f"Error reading existing config: {e}")
                return

        # 1. Update Schema if missing
        if "$schema" not in current_config:
            current_config["$schema"] = SCHEMA_URL
            
        # 2. Add Plugin
        plugins = current_config.get("plugin", [])
        if isinstance(plugins, str):
            plugins = [plugins]
        
        if PLUGIN_NAME not in plugins:
            print(f"Adding plugin: {PLUGIN_NAME}")
            plugins.append(PLUGIN_NAME)
        else:
            print(f"Plugin {PLUGIN_NAME} already exists.")
            
        current_config["plugin"] = plugins
        
        # 3. Add/Update Models
        providers = current_config.get("provider", {})
        google_provider = providers.get("google", {})
        existing_models = google_provider.get("models", {})
        
        print(f"Updating {len(NEW_MODELS)} model definitions...")
        existing_models.update(NEW_MODELS)
        
        google_provider["models"] = existing_models
        providers["google"] = google_provider
        current_config["provider"] = providers
        
        # Write back to file
        with open(config_file, 'w', encoding='utf-8') as f:
            json.dump(current_config, f, indent=2)
            
        print(f"\n✅ Successfully updated Opencode configuration at:")
        print(f"   {config_file}")
        print("\nPlease restart your editor or Opencode environment for changes to take effect.")
        
    except Exception as e:
        print(f"\n❌ Error updating configuration: {e}")

if __name__ == "__main__":
    main()
