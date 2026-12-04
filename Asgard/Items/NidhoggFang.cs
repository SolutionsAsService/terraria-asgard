using Microsoft.Xna.Framework;
using Terraria;
using Terraria.Audio;
using Terraria.GameContent.ItemDropRules;
using Terraria.ID;
using Terraria.ModLoader;

namespace Asgard.Items
{
    public class NidhoggFang : ModItem
    {
        public override void SetDefaults()
        {
            Item.width = 44;
            Item.height = 46;
            Item.rare = ItemRarityID.Red;
            Item.value = 190000;
            Item.damage = 70;
            Item.DamageType = DamageClass.Melee;
            Item.useTime = 20;
            Item.useAnimation = 20;
            Item.useStyle = ItemUseStyleID.Swing;
            Item.knockBack = 5.0f;
            Item.UseSound = new SoundStyle("Asgard/Sounds/swing_fang", 3) { MaxInstances = 4 };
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
            CreateRecipe().AddIngredient(ModContent.ItemType<Items.WyrmScale>(), 14).AddIngredient(ModContent.ItemType<Items.SacredRoot>(), 6).AddTile(TileID.MythrilAnvil).Register();
        }
    }
}
