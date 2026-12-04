using Microsoft.Xna.Framework;
using Terraria;
using Terraria.Audio;
using Terraria.GameContent.ItemDropRules;
using Terraria.ID;
using Terraria.ModLoader;

namespace Asgard.Items
{
    public class FreyrsPotion : ModItem
    {
        public override void SetStaticDefaults()
        {
            Item.ResearchUnlockCount = 20;
        }

        public override void SetDefaults()
        {
            Item.width = 26;
            Item.height = 34;
            Item.rare = ItemRarityID.Green;
            Item.value = 2000;
            Item.maxStack = 30;
            Item.useAnimation = 17;
            Item.useTime = 17;
            Item.useStyle = ItemUseStyleID.DrinkLiquid;
            Item.UseSound = new SoundStyle("Asgard/Sounds/gulp", 2) { MaxInstances = 3 };
            Item.consumable = true;
            Item.buffType = ModContent.BuffType<Buffs.FreyrsBlessing>();
            Item.buffTime = 36000;
        }

        public override void AddRecipes()
        {
            CreateRecipe().AddIngredient(ItemID.BottledWater, 1).AddIngredient(ModContent.ItemType<Items.ValhallaHoney>(), 1).AddIngredient(ModContent.ItemType<Items.YggdrasilFruit>(), 1).AddTile(TileID.Bottles).Register();
        }
    }
}
