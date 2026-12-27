
from unittest import TestCase, main as unittest_main
from xml.etree.ElementTree import fromstring
from BaroInterface import Item

class PriceAndListings_test (TestCase):
    pass

class VariantOf_test (TestCase):

    def test_empty_elements_are_not_inherited (self):
        mask = fromstring("""
            <Item identifier="divingmask" dir="Content/Items/Diving">
                <Price baseprice="100" />
                <Deconstruct time="10"><Item identifier="rubber" /></Deconstruct>
                <Fabricate><RequiredItem identifier="rubber" /></Fabricate>
                <InventoryIcon texture="Content/Items/Icons.png" sourcerect="0,0,57,62" />
                <Sprite texture="DivingMask.png" sourcerect="0,0,69,68" />
            </Item>""")
        clown = fromstring("""
            <Item identifier="clowndivingmask" variantof="divingmask" dir="Content/Items/JobGear">
                <Price />
                <Deconstruct />
                <Fabricate />
                <Fabricate><RequiredItem identifier="divingmask" /></Fabricate>
                <InventoryIcon />
                <Sprite texture="TalentGear.png" sourcerect="328,304,51,51" />
            </Item>""")
        clownAlt = fromstring("""
            <Item identifier="clowndivingmask_alt" variantof="clowndivingmask" dir="Content/Items/JobGear">
                <Sprite texture="TalentGear.png" sourcerect="334,301,40,56" />
            </Item>""")
        for e, variantOf in ((clownAlt, clown), (clown, mask)):
            with self.subTest(e.get("identifier")):
                item = Item.from_Element(e, {}, variantOf)
                assert item is not None
                self.assertIsNone(item.icon)
                self.assertIsNone(item.priceInfo)
                self.assertIsNone(item.deconsTo)
                self.assertEqual([r.required for r in item.recipes], [{"divingmask": 1}])

if __name__ == "__main__": unittest_main()
