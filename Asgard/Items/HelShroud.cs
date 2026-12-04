using Terraria;
using Terraria.ID;
using Terraria.Localization;
using Terraria.ModLoader;

namespace Asgard.Items
{
    [AutoloadEquip(EquipType.Body)]
    public class HelShroud : ModItem
    {
        public override void SetDefaults()
        {
            Item.width = 28;
            Item.height = 28;
            Item.value = 140000;
            Item.rare = ItemRarityID.Red;
            Item.defense = 14;
        }

        public override void UpdateEquip(Player player)
        {
            player.GetDamage(DamageClass.Generic) += 0.08f;
        }

        public override void AddRecipes()
        {
            CreateRecipe().AddIngredient(ModContent.ItemType<Items.HelsCrownShard>(), 8).AddIngredient(ModContent.ItemType<Items.FrostGiantTear>(), 4).AddIngredient(ItemID.Silk, 12).AddTile(TileID.MythrilAnvil).Register();
        }
    }
}
