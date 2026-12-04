using Microsoft.Xna.Framework;
using Terraria;
using Terraria.Audio;
using Terraria.GameContent.ItemDropRules;
using Terraria.ID;
using Terraria.ModLoader;

namespace Asgard.Items
{
    public class FreyrsTotem : ModItem
    {
        public override void SetDefaults()
        {
            Item.width = 36;
            Item.height = 32;
            Item.rare = ItemRarityID.Green;
            Item.value = 40000;
            Item.accessory = true;
            Item.defense = 0;
        }

        public override void UpdateAccessory(Player player, bool hideVisual)
        {
            player.statLifeMax2 += 40;
            player.lifeRegen += 2;
        }

        public override void AddRecipes()
        {
            CreateRecipe().AddIngredient(ModContent.ItemType<Items.Heartwood>(), 6).AddIngredient(ModContent.ItemType<Items.ValhallaHoney>(), 3).AddTile(TileID.Anvils).Register();
        }
    }
}
