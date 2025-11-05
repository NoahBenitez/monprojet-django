from model_bakery import baker

def test_filter_products_by_category_slug_and_in_stock():
    # Création de la catégorie et des produits
    cat = baker.make("products.Category", name="Papeterie", slug="papeterie")
    p_ok = baker.make("products.Product", category=cat, stock=10, price="2.00")
    p_zero = baker.make("products.Product", category=cat, stock=0, price="3.00")
    other = baker.make("products.Product", stock=5, price="5.00")

    # Requête avec filtres
    resp = client().get(
        "/api/products/?category=papeterie&in_stock=true&min_price=1&max_price=4&ordering=price"
    )

    assert resp.status_code == 200

    # Vérification des noms des produits retournés
    results = resp.json().get("results", [])  # sécurise l'accès à "results"
    names = [item["name"] for item in results]

    assert p_ok.name in names
    assert p_zero.name not in names
    assert other.name not in names
