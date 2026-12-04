using Microsoft.Xna.Framework;
using Terraria;
using Terraria.Audio;
using Terraria.GameContent.ItemDropRules;
using Terraria.ID;
using Terraria.ModLoader;

namespace Asgard.Items
{
    public class AcornOfRatatoskr : ModItem
    {
        public override void SetDefaults()
        {
            Item.width = 34;
            Item.height = 34;
            Item.rare = ItemRarityID.Green;
            Item.value = 30000;
            Item.accessory = true;
            Item.defense = 0;
        }

        public override void UpdateAccessory(Player player, bool hideVisual)
        {
            player.statLifeMax2 += 20;
            player.GetCritChance(DamageClass.Generic) += 6;
        }

        public override void AddRecipes()
        {
            CreateRecipe().AddIngredient(ModContent.ItemType<Items.RatatoskrAcorn>(), 3).AddIngredient(ModContent.ItemType<Items.Heartwood>(), 4).AddTile(TileID.Anvils).Register();
        }
    }
}
