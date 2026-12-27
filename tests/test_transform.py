import pandas
from src.program import transform


def test_price_quantity():
    c = [
        {
            "id" : 1,
            "products" : [{"id" : 2,
                           "title" : 'pierwsze',
                           "price" : 30.00,
                           "quantity" : -5,
                           "total" : 30,
                           "discountPercentage" : 10,
                           "discountedTotal" : 3
                           },
                        {"id" : 3,
                           "title" : 'drugie',
                           "price" : -30.00,
                           "quantity" : 5,
                           "total" : 30,
                           "discountPercentage" : 10,
                           "discountedTotal" : 3
                           },
                        {"id" : 4,
                           "title" : 'trzecie',
                           "price" : 30.00,
                           "quantity" : 5,
                           "total" : 150,
                           "discountPercentage" : 10,
                           "discountedTotal" : 3
                           }
                           ]
        }
    ]
    d1, d2 = transform(c)

    assert len(d1) == 1
    assert d1.iloc[0]['title'] == 'trzecie'
    assert d1.iloc[0]['savings'] == 147

def test_prodcuts_quantity():
    c = [
        {
            "id" : 1,
            "products" : [{"id" : 2,
                           "title" : 'pierwsze',
                           "price" : 30.00,
                           "quantity" : -5,
                           "total" : 30,
                           "discountPercentage" : 10,
                           "discountedTotal" : 3
                           },
                        {"id" : 3,
                           "title" : 'drugie',
                           "price" : -30.00,
                           "quantity" : 5,
                           "total" : 30,
                           "discountPercentage" : 10,
                           "discountedTotal" : 3
                           },
                        {"id" : 4,
                           "title" : 'trzecie',
                           "price" : 30.00,
                           "quantity" : 5,
                           "total" : 150,
                           "discountPercentage" : 10,
                           "discountedTotal" : 3
                           }
                           ],
            "total" : 150,
            "discountedTotal" : 12,
            "totalProducts" : 4,
            "totalQuantity" : 4,
        },
        {
            "id" : 2,
            "products" : [{"id" : 2,
                           "title" : 'pierwsze',
                           "price" : 30.00,
                           "quantity" : -5,
                           "total" : 30,
                           "discountPercentage" : 10,
                           "discountedTotal" : 3
                           },
                        {"id" : 3,
                           "title" : 'drugie',
                           "price" : -30.00,
                           "quantity" : 5,
                           "total" : 30,
                           "discountPercentage" : 10,
                           "discountedTotal" : 3
                           },
                        {"id" : 4,
                           "title" : 'trzecie',
                           "price" : 30.00,
                           "quantity" : 5,
                           "total" : 150,
                           "discountPercentage" : 10,
                           "discountedTotal" : 3
                           }
                           ],
            "total" : 150,
            "discountedTotal" : 12,
            "totalProducts" : -4,
            "totalQuantity" : 4,
        },
        {
            "id" : 3,
            "products" : [{"id" : 2,
                           "title" : 'pierwsze',
                           "price" : 30.00,
                           "quantity" : -5,
                           "total" : 30,
                           "discountPercentage" : 10,
                           "discountedTotal" : 3
                           },
                        {"id" : 3,
                           "title" : 'drugie',
                           "price" : -30.00,
                           "quantity" : 5,
                           "total" : 30,
                           "discountPercentage" : 10,
                           "discountedTotal" : 3
                           },
                        {"id" : 4,
                           "title" : 'trzecie',
                           "price" : 30.00,
                           "quantity" : 5,
                           "total" : 150,
                           "discountPercentage" : 10,
                           "discountedTotal" : 3
                           }
                           ],
            "total" : 150,
            "discountedTotal" : 12,
            "totalProducts" : 4,
            "totalQuantity" : -4,
        },
        {
            "id" : 1,
            "products" : [{"id" : 2,
                           "title" : 'pierwsze',
                           "price" : 30.00,
                           "quantity" : -5,
                           "total" : 30,
                           "discountPercentage" : 10,
                           "discountedTotal" : 3
                           },
                        {"id" : 3,
                           "title" : 'drugie',
                           "price" : -30.00,
                           "quantity" : 5,
                           "total" : 30,
                           "discountPercentage" : 10,
                           "discountedTotal" : 3
                           },
                        {"id" : 4,
                           "title" : 'trzecie',
                           "price" : 30.00,
                           "quantity" : 5,
                           "total" : 150,
                           "discountPercentage" : 10,
                           "discountedTotal" : 3
                           }
                           ],
            "total" : 150,
            "discountedTotal" : 12,
            "totalProducts" : 14,
            "totalQuantity" : 34
        }
    ]
    d1, d2 = transform(c)

    assert len(d2) == 1
    assert d2.iloc[0]["total_products"] == 4
    assert d2.iloc[0]['discount_amount'] == 138