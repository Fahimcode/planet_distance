from skyfield.api import load

# تحميل بيانات النظام الشمسي
planets = load('de421.bsp')

# تحميل الوقت الحالي من نظامك
ts = load.timescale()
t = ts.now()

# الكواكب المتاحة
available_planets = [
    'mercury', 'venus', 'earth', 'mars',
    'jupiter', 'saturn', 'uranus', 'neptune'
]

print("🌞 Available planets in the solar system:")
print(", ".join(available_planets))

# أخذ الإدخال من المستخدم
planet1_name = input("\nEnter the first planet: ").strip().lower()
planet2_name = input("Enter the second planet: ").strip().lower()

# التحقق من صحة الأسماء
if planet1_name not in available_planets or planet2_name not in available_planets:
    print("⚠️ One or both planet names are invalid! Please check the spelling.")
else:
    # الحصول على الكواكب
    planet1 = planets[planet1_name]
    planet2 = planets[planet2_name]

    # حساب مواقع الكواكب
    position1 = planet1.at(t)
    position2 = planet2.at(t)

    # ✅ الطريقة الصحيحة الجديدة لحساب المسافة
    distance_km = (position2 - position1).distance().km
    distance_au = (position2 - position1).distance().au  # المسافة بوحدة فلكية

    # عرض النتيجة
    print(f"\n🚀 The current distance between {planet1_name.capitalize()} and {planet2_name.capitalize()} is:")
    print(f"{distance_km:,.0f} km")
    print(f"≈ {distance_au:.3f} AU (astronomical units)")
