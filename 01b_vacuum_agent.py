area = {
    "A": input("Enter status of Area A (clean/dirty): ").strip().lower(),
    "B": input("Enter status of Area B (clean/dirty): ").strip().lower(),
}
position = input("Enter vacuum position (A/B): ").strip().upper()
if position not in area or any(s not in ("clean", "dirty") for s in area.values()):
    raise SystemExit("Use A or B for position and clean or dirty for each area.")

print("\n--- Vacuum Cleaner Starting ---")
while "dirty" in area.values():
    print("Vacuum is in Area", position)
    if area[position] == "dirty":
        print("Cleaning Area", position)
        area[position] = "clean"
    else:
        print("Area", position, "is already clean.")
    position = "B" if position == "A" else "A"

print("Area A:", area["A"])
print("Area B:", area["B"])
print("Both areas are clean!")
