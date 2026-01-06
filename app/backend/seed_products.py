import asyncio
from motor.motor_asyncio import AsyncIOMotorClient
import os
from dotenv import load_dotenv
from pathlib import Path
from datetime import datetime, timezone

ROOT_DIR = Path(__file__).parent
load_dotenv(ROOT_DIR / '.env')

mongo_url = os.environ['MONGO_URL']
client = AsyncIOMotorClient(mongo_url)
db = client[os.environ['DB_NAME']]

products = [
    {
        "id": "prod-1",
        "name": "Seramik Vazo Seti",
        "description": "El yapımı seramik vazolar. Evinize şıklık katar.",
        "price": 249.99,
        "category": "Ev Dekorasyonu",
        "image": "https://images.unsplash.com/photo-1677761821976-4a2b4ed29437?crop=entropy&cs=srgb&fm=jpg&q=85",
        "features": ["El yapımı", "Doğal malzemeler", "3'lü set"],
        "stock": 50,
        "created_at": datetime.now(timezone.utc).isoformat()
    },
    {
        "id": "prod-2",
        "name": "Keten Alışveriş Çantası",
        "description": "Çevre dostu, şık ve dayanıklı keten çanta.",
        "price": 89.99,
        "category": "Aksesuar",
        "image": "https://images.pexels.com/photos/6786895/pexels-photo-6786895.jpeg",
        "features": ["Çevre dostu", "Geniş hacim", "Dayanıklı"],
        "stock": 100,
        "created_at": datetime.now(timezone.utc).isoformat()
    },
    {
        "id": "prod-3",
        "name": "Organik Sabun Seti",
        "description": "Doğal ve organik sabunlar. Cildiniz için özel formül.",
        "price": 149.99,
        "category": "Kişisel Bakım",
        "image": "https://images.unsplash.com/photo-1607006555278-8d2de55615e2?crop=entropy&cs=srgb&fm=jpg&q=85",
        "features": ["Organik içerik", "El yapımı", "4'lü set", "Doğal kokular"],
        "stock": 75,
        "created_at": datetime.now(timezone.utc).isoformat()
    },
    {
        "id": "prod-4",
        "name": "Minimalist Duvar Saati",
        "description": "Modern tasarımlı duvar saati. Her mekana uyum sağlar.",
        "price": 199.99,
        "category": "Ev Dekorasyonu",
        "image": "https://images.unsplash.com/photo-1563861826100-9cb868fdbe1c?crop=entropy&cs=srgb&fm=jpg&q=85",
        "features": ["Minimalist tasarım", "Sessiz hareket", "Garantili"],
        "stock": 40,
        "created_at": datetime.now(timezone.utc).isoformat()
    },
    {
        "id": "prod-5",
        "name": "Deri Cüzdan",
        "description": "Hakiki deri cüzdan. Şık ve kullanışlı.",
        "price": 179.99,
        "category": "Aksesuar",
        "image": "https://images.unsplash.com/photo-1627123424574-724758594e93?crop=entropy&cs=srgb&fm=jpg&q=85",
        "features": ["Hakiki deri", "Çok bölmeli", "RFID korumalı"],
        "stock": 60,
        "created_at": datetime.now(timezone.utc).isoformat()
    },
    {
        "id": "prod-6",
        "name": "Aromaterapi Mum Seti",
        "description": "Rahatlatıcı kokulu mumlar. Özel karışımlar.",
        "price": 129.99,
        "category": "Kişisel Bakım",
        "image": "https://images.unsplash.com/photo-1602874801006-22288a0b5e7c?crop=entropy&cs=srgb&fm=jpg&q=85",
        "features": ["Doğal balmumu", "Uzun yanma süresi", "5 farklı koku"],
        "stock": 80,
        "created_at": datetime.now(timezone.utc).isoformat()
    },
    {
        "id": "prod-7",
        "name": "Bambu Mutfak Aletleri",
        "description": "Çevre dostu bambu mutfak alet seti.",
        "price": 169.99,
        "category": "Ev Dekorasyonu",
        "image": "https://images.unsplash.com/photo-1556909212-d5b604d0c90d?crop=entropy&cs=srgb&fm=jpg&q=85",
        "features": ["Bambu malzeme", "Yapışmaz", "6 parça"],
        "stock": 55,
        "created_at": datetime.now(timezone.utc).isoformat()
    },
    {
        "id": "prod-8",
        "name": "Yün Bere",
        "description": "Sıcak tutan, yumuşak yün bere.",
        "price": 79.99,
        "category": "Aksesuar",
        "image": "https://images.unsplash.com/photo-1576871337632-b9aef4c17ab9?crop=entropy&cs=srgb&fm=jpg&q=85",
        "features": ["Saf yün", "Tek beden", "Yıkanabilir"],
        "stock": 90,
        "created_at": datetime.now(timezone.utc).isoformat()
    }
]

async def seed_data():
    await db.products.delete_many({})
    await db.products.insert_many(products)
    print(f"{len(products)} ürün eklendi!")
    
asyncio.run(seed_data())
