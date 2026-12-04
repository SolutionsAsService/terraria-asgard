using Terraria;
using Terraria.ID;
using Terraria.Localization;
using Terraria.ModLoader;

namespace Asgard.Items
{
    [AutoloadEquip(EquipType.Head)]
    public class DraugrHelm : ModItem
    {
        public override void SetDefaults()
        {
            Item.width = 28;
            Item.height = 28;
            Item.value = 12000;
            Item.rare = ItemRarityID.Green;
            Item.defense = 5;
        }

        public override void UpdateEquip(Player player)
        {
            player.GetCritChance(DamageClass.Generic) += 3;
        }

        public override bool IsArmorSet(Item head, Item body, Item legs)
        {
            return head.type == ModContent.ItemType<DraugrHelm>() && body.type == ModContent.ItemType<DraugrMail>() && legs.type == ModContent.ItemType<DraugrGreaves>();
        }

        public override void UpdateArmorSet(Player player)
        {
            player.setBonus = Language.GetTextValue("Mods.Asgard.SetBonus.DraugrArmor");
            player.lifeRegen += 2;
            player.GetDamage(DamageClass.Generic) += 0.06f;
        }

        public override void AddRecipes()
        {
            CreateRecipe().AddIngredient(ModContent.ItemType<Items.RuneStone>(), 8).AddIngredient(ItemID.IronBar, 10).AddIngredient(ItemID.Bone, 8).AddTile(TileID.Anvils).Register();
        }
    }
}
