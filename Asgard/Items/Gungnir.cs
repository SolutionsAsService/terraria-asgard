using Microsoft.Xna.Framework;
using Terraria;
using Terraria.Audio;
using Terraria.GameContent.ItemDropRules;
using Terraria.ID;
using Terraria.ModLoader;

namespace Asgard.Items
{
    public class Gungnir : ModItem
    {
        public override void SetDefaults()
        {
            Item.width = 52;
            Item.height = 52;
            Item.rare = ItemRarityID.Pink;
            Item.value = 140000;
            Item.damage = 54;
            Item.DamageType = DamageClass.Melee;
            Item.useTime = 22;
            Item.useAnimation = 22;
            Item.useStyle = ItemUseStyleID.Swing;
            Item.knockBack = 6.0f;
            Item.UseSound = new SoundStyle("Asgard/Sounds/swing_gungnir", 3) { MaxInstances = 4 };
            Item.autoReuse = true;
        }

        public override void ModifyHitNPC(Player player, NPC target, ref NPC.HitModifiers modifiers)
        {
            if (false)
            {
                modifiers.FinalDamage *= 1.4f;
            }
        }

        public override void AddRecipes()
        {
            CreateRecipe().AddIngredient(ModContent.ItemType<Items.Heartwood>(), 10).AddIngredient(ItemID.GoldBar, 12).AddIngredient(ModContent.ItemType<Items.MimirGlass>(), 4).AddIngredient(ModContent.ItemType<Items.RuneStone>(), 6).AddTile(TileID.MythrilAnvil).Register();
        }
    }
}
