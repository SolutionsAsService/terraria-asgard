using Terraria;
using Terraria.ID;
using Terraria.Localization;
using Terraria.ModLoader;

namespace Asgard.Items
{
    [AutoloadEquip(EquipType.Head)]
    public class EinherjarHelm : ModItem
    {
        public override void SetDefaults()
        {
            Item.width = 28;
            Item.height = 28;
            Item.value = 60000;
            Item.rare = ItemRarityID.Pink;
            Item.defense = 14;
        }

        public override void UpdateEquip(Player player)
        {
            player.GetDamage(DamageClass.Generic) += 0.05f;
        }

        public override bool IsArmorSet(Item head, Item body, Item legs)
        {
            return head.type == ModContent.ItemType<EinherjarHelm>() && body.type == ModContent.ItemType<EinherjarPlate>() && legs.type == ModContent.ItemType<EinherjarGreaves>();
        }

        public override void UpdateArmorSet(Player player)
        {
            player.setBonus = Language.GetTextValue("Mods.Asgard.SetBonus.EinherjarArmor");
            player.statLifeMax2 += 40;
            player.GetDamage(DamageClass.Generic) += 0.14f;
        }

        public override void AddRecipes()
        {
            CreateRecipe().AddIngredient(ModContent.ItemType<Items.ThunderIron>(), 10).AddIngredient(ModContent.ItemType<Items.RuneStone>(), 8).AddIngredient(ItemID.HallowedBar, 8).AddTile(TileID.MythrilAnvil).Register();
        }
    }
}
