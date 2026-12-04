using Terraria;
using Terraria.ID;
using Terraria.Localization;
using Terraria.ModLoader;

namespace Asgard.Items
{
    [AutoloadEquip(EquipType.Head)]
    public class WargHood : ModItem
    {
        public override void SetDefaults()
        {
            Item.width = 28;
            Item.height = 28;
            Item.value = 12000;
            Item.rare = ItemRarityID.Green;
            Item.defense = 4;
        }

        public override void UpdateEquip(Player player)
        {
            player.GetCritChance(DamageClass.Generic) += 4;
        }

        public override bool IsArmorSet(Item head, Item body, Item legs)
        {
            return head.type == ModContent.ItemType<WargHood>() && body.type == ModContent.ItemType<WargJerkin>() && legs.type == ModContent.ItemType<WargWraps>();
        }

        public override void UpdateArmorSet(Player player)
        {
            player.setBonus = Language.GetTextValue("Mods.Asgard.SetBonus.WargArmor");
            player.GetCritChance(DamageClass.Generic) += 12;
            player.noKnockback = true;
        }

        public override void AddRecipes()
        {
            CreateRecipe().AddIngredient(ModContent.ItemType<Items.WargPelt>(), 8).AddIngredient(ModContent.ItemType<Items.Heartwood>(), 4).AddTile(TileID.Anvils).Register();
        }
    }
}
