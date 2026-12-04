using Microsoft.Xna.Framework;
using Terraria;
using Terraria.Audio;
using Terraria.GameContent.ItemDropRules;
using Terraria.ID;
using Terraria.ModLoader;

namespace Asgard.Items
{
    public class ValkyrieSpear : ModItem
    {
        public override void SetDefaults()
        {
            Item.width = 52;
            Item.height = 56;
            Item.rare = ItemRarityID.Lime;
            Item.value = 80000;
            Item.damage = 46;
            Item.DamageType = DamageClass.Melee;
            Item.useTime = 17;
            Item.useAnimation = 17;
            Item.useStyle = ItemUseStyleID.Swing;
            Item.knockBack = 4.5f;
            Item.UseSound = new SoundStyle("Asgard/Sounds/swing_valkyrie", 3) { MaxInstances = 4 };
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
            CreateRecipe().AddIngredient(ModContent.ItemType<Items.ValkyrieFeather>(), 8).AddIngredient(ItemID.SilverBar, 10).AddIngredient(ModContent.ItemType<Items.RuneStone>(), 3).AddTile(TileID.Anvils).Register();
        }
    }
}
