
from database.database import Database
from database.schema import DatabaseSchema
from services.supplier_service import SupplierService


def test_supplier_service():

    database = Database()
    schema = DatabaseSchema(database)
    schema.create_tables()

    service = SupplierService(database)

    # 1. Add supplier
    supplier_id = service.add_supplier("Ahmed Traders", "03001234567")
    print("1. Add supplier: PASSED")

    # 2. Get supplier
    supplier = service.get_supplier(supplier_id)
    assert supplier["name"] == "Ahmed Traders"
    print("2. Get supplier: PASSED")

    # 3. Get all suppliers
    suppliers = service.get_all_suppliers()
    assert len(suppliers) > 0
    print("3. Get all suppliers: PASSED")

    # 4. Update supplier
    service.update_supplier(supplier_id, "Ali Traders", "03111234567")

    updated_supplier = service.get_supplier(supplier_id)
    assert updated_supplier["name"] == "Ali Traders"
    assert updated_supplier["phone"] == "03111234567"
    print("4. Update supplier: PASSED")

    # 5. Delete supplier
    service.delete_supplier(supplier_id)

    deleted_supplier = service.get_supplier(supplier_id)
    assert deleted_supplier is None
    print("5. Delete supplier: PASSED")

    print("\nALL SUPPLIER TESTS COMPLETED!")


if __name__ == "__main__":
    test_supplier_service()
