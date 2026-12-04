using Terraria;
using Terraria.ID;
using Terraria.Localization;
using Terraria.ModLoader;

namespace Asgard.Items
{
    [AutoloadEquip(EquipType.Body)]
    public class DraugrMail : ModItem
    {
        public override void SetDefaults()
        {
            Item.width = 28;
            Item.height = 28;
            Item.value = 16000;
            Item.rare = ItemRarityID.Green;
            Item.defense = 6;
        }

        public override void UpdateEquip(Player player)
        {
            player.statLifeMax2 += 20;
        }

        public override void AddRecipes()
        {
            CreateRecipe().AddIngredient(ModContent.ItemType<Items.RuneStone>(), 10).AddIngredient(ItemID.IronBar, 16).AddIngredient(ItemID.Bone, 12).AddTile(TileID.Anvils).Register();
        }
    }
}
