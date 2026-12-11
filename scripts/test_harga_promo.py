"""Run: python3 scripts/test_harga_promo.py  — weekend promo rule: every treatment is 50% off the normal price."""
from harga_promo import harga_promo, SLIDES, SLIDES_COWOK

def test_single_price_is_halved():
    assert harga_promo('50.000') == '25.000'
    assert harga_promo('25.000') == '12.500'
    assert harga_promo('175.000') == '87.500'

def test_range_halves_both_ends():
    assert harga_promo('650.000 - 1.000.000') == '325.000 - 500.000'
    assert harga_promo('2.000 - 3.000') == '1.000 - 1.500'

def test_start_price_in_k():
    assert harga_promo('Start 100K') == 'Start 50K'

def test_price_list_is_complete():
    assert sum(len(rows) for _, secs in SLIDES for _, rows in secs) == 87

def test_cowok_prices_are_halved():
    normal = {r[0]: r[1] for _, secs in SLIDES_COWOK for _, rows in secs for r in rows}
    assert harga_promo(normal['Anak & Pelajar']) == '12.500'
    assert harga_promo(normal['Dewasa (only cut)']) == '17.500'
    assert harga_promo(normal['Paket GPS (Ganteng Pisan Sob)']) == '50.000'
    assert harga_promo(normal['Colouring Bleaching']) == '175.000'

def test_cowok_price_list_is_complete():
    assert sum(len(rows) for _, secs in SLIDES_COWOK for _, rows in secs) == 21

if __name__ == '__main__':
    for n, f in list(globals().items()):
        if n.startswith('test_'): f(); print('ok', n)
