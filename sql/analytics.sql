CREATE OR REPLACE VIEW sprzedaz AS
SELECT cart_id, SUM(total) as laczna_sprzedaz_przed, SUM(discounted_total) as laczna_sprzedaz_po
FROM products
GROUP BY cart_id;

CREATE OR REPLACE VIEW top_uzytkownik AS
SELECT user_id, RANK() OVER(ORDER BY SUM(total) DESC) as ranking
FROM carts
GROUP BY user_id;


CREATE OR REPLACE VIEW sredni_rabat AS
SELECT product_id, AVG(discount_percentage) as sredni_rabat, SUM(quantity) as liczba_sprzedanych_sztuk
FROM products
GROUP BY product_id