import requests
import sys
import json
from datetime import datetime

class ECommerceAPITester:
    def __init__(self, base_url="https://quickshop-153.preview.emergentagent.com"):
        self.base_url = base_url
        self.api_url = f"{base_url}/api"
        self.tests_run = 0
        self.tests_passed = 0
        self.failed_tests = []
        self.test_product_id = None
        self.test_order_id = None

    def run_test(self, name, method, endpoint, expected_status, data=None, params=None):
        """Run a single API test"""
        url = f"{self.api_url}/{endpoint}"
        headers = {'Content-Type': 'application/json'}

        self.tests_run += 1
        print(f"\n🔍 Testing {name}...")
        print(f"   URL: {url}")
        
        try:
            if method == 'GET':
                response = requests.get(url, headers=headers, params=params)
            elif method == 'POST':
                response = requests.post(url, json=data, headers=headers)
            elif method == 'PUT':
                response = requests.put(url, json=data, headers=headers)
            elif method == 'DELETE':
                response = requests.delete(url, headers=headers)

            success = response.status_code == expected_status
            if success:
                self.tests_passed += 1
                print(f"✅ Passed - Status: {response.status_code}")
                try:
                    return success, response.json() if response.text else {}
                except:
                    return success, {}
            else:
                print(f"❌ Failed - Expected {expected_status}, got {response.status_code}")
                print(f"   Response: {response.text[:200]}...")
                self.failed_tests.append({
                    "test": name,
                    "expected": expected_status,
                    "actual": response.status_code,
                    "response": response.text[:200]
                })
                return False, {}

        except Exception as e:
            print(f"❌ Failed - Error: {str(e)}")
            self.failed_tests.append({
                "test": name,
                "error": str(e)
            })
            return False, {}

    def test_api_root(self):
        """Test API root endpoint"""
        return self.run_test("API Root", "GET", "", 200)

    def test_get_products(self):
        """Test getting all products"""
        success, response = self.run_test("Get All Products", "GET", "products", 200)
        if success and isinstance(response, list):
            print(f"   Found {len(response)} products")
            if len(response) > 0:
                self.test_product_id = response[0].get('id')
                print(f"   Using product ID for tests: {self.test_product_id}")
        return success

    def test_get_categories(self):
        """Test getting categories"""
        success, response = self.run_test("Get Categories", "GET", "categories", 200)
        if success and isinstance(response, list):
            print(f"   Found {len(response)} categories")
        return success

    def test_get_products_by_category(self):
        """Test filtering products by category"""
        return self.run_test("Get Products by Category", "GET", "products", 200, params={"category": "Elektronik"})

    def test_get_single_product(self):
        """Test getting a single product"""
        if not self.test_product_id:
            print("⚠️  Skipping - No product ID available")
            return False
        return self.run_test("Get Single Product", "GET", f"products/{self.test_product_id}", 200)

    def test_create_product(self):
        """Test creating a new product"""
        product_data = {
            "name": "Test Ürün",
            "description": "Test açıklaması",
            "price": 99.99,
            "category": "Test",
            "image": "https://via.placeholder.com/300",
            "features": ["Test özellik 1", "Test özellik 2"],
            "stock": 50
        }
        success, response = self.run_test("Create Product", "POST", "products", 200, data=product_data)
        if success and response.get('id'):
            self.test_product_id = response['id']
            print(f"   Created product with ID: {self.test_product_id}")
        return success

    def test_update_product(self):
        """Test updating a product"""
        if not self.test_product_id:
            print("⚠️  Skipping - No product ID available")
            return False
        
        update_data = {
            "name": "Updated Test Ürün",
            "description": "Updated test açıklaması",
            "price": 149.99,
            "category": "Test",
            "image": "https://via.placeholder.com/300",
            "features": ["Updated özellik"],
            "stock": 25
        }
        return self.run_test("Update Product", "PUT", f"products/{self.test_product_id}", 200, data=update_data)

    def test_create_review(self):
        """Test creating a product review"""
        if not self.test_product_id:
            print("⚠️  Skipping - No product ID available")
            return False
        
        review_data = {
            "product_id": self.test_product_id,
            "user_name": "Test User",
            "rating": 5,
            "comment": "Harika bir ürün!"
        }
        return self.run_test("Create Review", "POST", "reviews", 200, data=review_data)

    def test_get_reviews(self):
        """Test getting product reviews"""
        if not self.test_product_id:
            print("⚠️  Skipping - No product ID available")
            return False
        return self.run_test("Get Product Reviews", "GET", f"reviews/{self.test_product_id}", 200)

    def test_create_order(self):
        """Test creating an order"""
        if not self.test_product_id:
            print("⚠️  Skipping - No product ID available")
            return False
        
        order_data = {
            "items": [
                {
                    "product_id": self.test_product_id,
                    "name": "Test Ürün",
                    "quantity": 2,
                    "price": 99.99
                }
            ],
            "total_amount": 199.98,
            "customer_name": "Test Müşteri",
            "customer_email": "test@example.com",
            "customer_phone": "05551234567",
            "address": "Test Adres",
            "city": "İstanbul"
        }
        success, response = self.run_test("Create Order", "POST", "orders", 200, data=order_data)
        if success and response.get('id'):
            self.test_order_id = response['id']
            print(f"   Created order with ID: {self.test_order_id}")
        return success

    def test_get_order(self):
        """Test getting an order"""
        if not self.test_order_id:
            print("⚠️  Skipping - No order ID available")
            return False
        return self.run_test("Get Order", "GET", f"orders/{self.test_order_id}", 200)

    def test_payment_processing(self):
        """Test payment processing (mocked)"""
        if not self.test_order_id:
            print("⚠️  Skipping - No order ID available")
            return False
        
        payment_data = {
            "order_id": self.test_order_id,
            "card_holder_name": "Test User",
            "card_number": "4111111111111111",
            "expire_month": "12",
            "expire_year": "25",
            "cvc": "123"
        }
        return self.run_test("Process Payment", "POST", "payment", 200, data=payment_data)

    def test_delete_product(self):
        """Test deleting a product"""
        if not self.test_product_id:
            print("⚠️  Skipping - No product ID available")
            return False
        return self.run_test("Delete Product", "DELETE", f"products/{self.test_product_id}", 200)

    def test_404_endpoints(self):
        """Test 404 responses for non-existent resources"""
        success1 = self.run_test("Get Non-existent Product", "GET", "products/non-existent-id", 404)
        success2 = self.run_test("Get Non-existent Order", "GET", "orders/non-existent-id", 404)
        return success1 and success2

def main():
    print("🚀 Starting E-Commerce API Tests")
    print("=" * 50)
    
    tester = ECommerceAPITester()
    
    # Run all tests
    test_methods = [
        tester.test_api_root,
        tester.test_get_products,
        tester.test_get_categories,
        tester.test_get_products_by_category,
        tester.test_get_single_product,
        tester.test_create_product,
        tester.test_update_product,
        tester.test_create_review,
        tester.test_get_reviews,
        tester.test_create_order,
        tester.test_get_order,
        tester.test_payment_processing,
        tester.test_404_endpoints,
        tester.test_delete_product
    ]
    
    for test_method in test_methods:
        test_method()
    
    # Print results
    print("\n" + "=" * 50)
    print("📊 TEST RESULTS")
    print("=" * 50)
    print(f"Tests run: {tester.tests_run}")
    print(f"Tests passed: {tester.tests_passed}")
    print(f"Tests failed: {tester.tests_run - tester.tests_passed}")
    print(f"Success rate: {(tester.tests_passed / tester.tests_run * 100):.1f}%")
    
    if tester.failed_tests:
        print("\n❌ FAILED TESTS:")
        for failure in tester.failed_tests:
            print(f"  - {failure.get('test', 'Unknown')}")
            if 'error' in failure:
                print(f"    Error: {failure['error']}")
            else:
                print(f"    Expected: {failure.get('expected')}, Got: {failure.get('actual')}")
    
    return 0 if tester.tests_passed == tester.tests_run else 1

if __name__ == "__main__":
    sys.exit(main())