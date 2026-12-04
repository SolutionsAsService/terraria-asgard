using Terraria;
using Terraria.ID;
using Terraria.Localization;
using Terraria.ModLoader;

namespace Asgard.Items
{
    [AutoloadEquip(EquipType.Body)]
    public class ValkyrieCuirass : ModItem
    {
        public override void SetDefaults()
        {
            Item.width = 28;
            Item.height = 28;
            Item.value = 90000;
            Item.rare = ItemRarityID.Lime;
            Item.defense = 13;
        }

        public override void UpdateEquip(Player player)
        {
            player.GetDamage(DamageClass.Generic) += 0.06f;
        }

        public override void AddRecipes()
        {
            CreateRecipe().AddIngredient(ModContent.ItemType<Items.ValkyrieFeather>(), 14).AddIngredient(ItemID.SilverBar, 14).AddIngredient(ModContent.ItemType<Items.RuneStone>(), 8).AddTile(TileID.Anvils).Register();
        }
    }
}
