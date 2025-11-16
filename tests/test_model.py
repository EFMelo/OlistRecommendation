import pytest
from src.run_recommendation_pipeline import run_recommendation_pipeline


def test_pipeline_customer_with_many_products():
    """
    Customer: 0d861a5e4dd6a9079d89e1330848f0ab
    Has 8 purchased products.
    Recommending top 10 products should yield:
        precision@10 = 0.8
        recall@10 = 1.0
    """
    customer_id = "0d861a5e4dd6a9079d89e1330848f0ab"
    metrics = run_recommendation_pipeline(customer_id=customer_id, top_k=10)

    assert isinstance(metrics, dict)
    assert metrics["precision@k"] == 0.8
    assert metrics["recall@k"] == 1.0
    assert metrics["num_hits"] == 8


def test_pipeline_customer_with_single_product_no_hits():
    """
    Customer: ed0271e0b7da060a393796590e7b737a
    Has 1 purchased product.
    Recommending top_5 should produce:
        precision@5 = 0
        recall@5 = 0
    """
    customer_id = "ed0271e0b7da060a393796590e7b737a"
    metrics = run_recommendation_pipeline(customer_id=customer_id, top_k=5)

    assert metrics["precision@k"] == 0
    assert metrics["recall@k"] == 0
    assert metrics["num_hits"] == 0


def test_pipeline_invalid_customer_id():
    """
    Invalid customer ID should raise ValueError.
    Example: order_id instead of customer_id.
    """
    invalid_id = "ca3625898fbd48669d50701aba51cd5f"

    with pytest.raises(ValueError):
        run_recommendation_pipeline(customer_id=invalid_id, top_k=5)
