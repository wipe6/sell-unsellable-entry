import os

entry = """$429,000 · 3 bed · 2 bath — Sun-drenched heritage cottage with unforgettable character, moments from everything you love. Key features: (1) a chef-inspired kitchen with vintage sloping floors that guide spills conveniently toward the garden; (2) a serene lower-level retreat with ambient humming, ideal for meditation or light denial; (3) a breezy open-air roofline offering seasonal stargazing from every bedroom. Fresh paint, original details, and a garden that practically waters itself whenever it rains indoors. The standard as-is addendum references periodic moisture events and enhanced roofline ventilation. Perfect for buyers seeking charm, privacy, and a home that keeps life interesting. Viewing highly recommended before the next storm."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(entry)
print(entry)
