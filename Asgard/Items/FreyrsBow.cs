using Microsoft.Xna.Framework;
using Terraria;
using Terraria.Audio;
using Terraria.GameContent.ItemDropRules;
using Terraria.ID;
using Terraria.ModLoader;

namespace Asgard.Items
{
    public class FreyrsBow : ModItem
    {
        public override void SetDefaults()
        {
            Item.width = 28;
            Item.height = 54;
            Item.rare = ItemRarityID.Green;
            Item.value = 30000;
            Item.damage = 34;
            Item.DamageType = DamageClass.Ranged;
            Item.useTime = 17;
            Item.useAnimation = 17;
            Item.useStyle = ItemUseStyleID.Shoot;
            Item.noMelee = true;
            Item.knockBack = 2.5f;
            Item.UseSound = new SoundStyle("Asgard/Sounds/bow_freyr", 3) { MaxInstances = 4 };
            Item.autoReuse = true;
            Item.shoot = ProjectileID.WoodenArrowFriendly;
            Item.shootSpeed = 14.0f;
            Item.useAmmo = AmmoID.Arrow;
        }

        public override void AddRecipes()
        {
            CreateRecipe().AddIngredient(ModContent.ItemType<Items.Heartwood>(), 8).AddIngredient(ModContent.ItemType<Items.SpindleThread>(), 4).AddTile(TileID.Anvils).Register();
        }
    }
}
