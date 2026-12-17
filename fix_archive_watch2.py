import re

with open("pdfsorter.py", "r", encoding="utf-8") as f:
    code = f.read()

old_block = """            if not category_changed and not (has_mapping and mapped_sub
                                             or has_template and template_sub
                                             or has_learned_types and _learned_sub):
                # No matching folder word just means we cannot infer its type.
                # Multiple mapped destinations are a real conflict, so queue them.
                unresolved_template = has_template and not template_sub
                unresolved_learned = has_learned_types and not _learned_sub
                if len(mapped_targets) < 2 and not unresolved_template and not unresolved_learned:
                    return"""

new_block = """            if not category_changed:
                if len(mapped_targets) >= 2:
                    pass  # Explicit conflict between multiple mapped words
                elif expected is None:
                    # We do not have a definitive destination to compare against.
                    # We cannot prove the current subfolder is wrong.
                    return"""

if old_block in code:
    code = code.replace(old_block, new_block)
    with open("pdfsorter.py", "w", encoding="utf-8") as f:
        f.write(code)
    print("Replaced!")
else:
    print("Not found exactly.")
