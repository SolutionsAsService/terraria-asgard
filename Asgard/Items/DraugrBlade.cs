using Microsoft.Xna.Framework;
using Terraria;
using Terraria.Audio;
using Terraria.GameContent.ItemDropRules;
using Terraria.ID;
using Terraria.ModLoader;

namespace Asgard.Items
{
    public class DraugrBlade : ModItem
    {
        public override void SetDefaults()
        {
            Item.width = 46;
            Item.height = 44;
            Item.rare = ItemRarityID.Blue;
            Item.value = 9000;
            Item.damage = 24;
            Item.DamageType = DamageClass.Melee;
            Item.useTime = 25;
            Item.useAnimation = 25;
            Item.useStyle = ItemUseStyleID.Swing;
            Item.knockBack = 4.0f;
            Item.UseSound = new SoundStyle("Asgard/Sounds/swing_draugr", 3) { MaxInstances = 4 };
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
            CreateRecipe().AddIngredient(ItemID.IronBar, 8).AddIngredient(ModContent.ItemType<Items.RuneStone>(), 2).AddTile(TileID.Anvils).Register();
        }
    }
}
