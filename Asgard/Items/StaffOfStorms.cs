using Microsoft.Xna.Framework;
using Terraria;
using Terraria.Audio;
using Terraria.GameContent.ItemDropRules;
using Terraria.ID;
using Terraria.ModLoader;

namespace Asgard.Items
{
    public class StaffOfStorms : ModItem
    {
        public override void SetDefaults()
        {
            Item.width = 44;
            Item.height = 54;
            Item.rare = ItemRarityID.Lime;
            Item.value = 70000;
            Item.damage = 40;
            Item.DamageType = DamageClass.Magic;
            Item.mana = 12;
            Item.noMelee = true;
            Item.useTime = 28;
            Item.useAnimation = 28;
            Item.useStyle = ItemUseStyleID.Shoot;
            Item.knockBack = 5.0f;
            Item.UseSound = new SoundStyle("Asgard/Sounds/storm_staff", 2) { MaxInstances = 3 };
            Item.autoReuse = true;
            Item.shoot = ModContent.ProjectileType<Projectiles.ThorBolt>();
            Item.shootSpeed = 14.0f;
        }

        public override void AddRecipes()
        {
            CreateRecipe().AddIngredient(ModContent.ItemType<Items.ThunderIron>(), 10).AddIngredient(ModContent.ItemType<Items.Heartwood>(), 6).AddIngredient(ItemID.Cloud, 12).AddTile(TileID.MythrilAnvil).Register();
        }
    }
}
