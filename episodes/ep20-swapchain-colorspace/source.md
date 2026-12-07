# Episode 16 — source note

The episode's source is the owner-approved script draft of Dec 3,
2026 (files/doc-review/ep16-swapchain-colorspace-script-draft-2026-12-03.md),
used verbatim as the narration in script.md. The episode leans on
material the series already taught and re-teaches none of it:
Episode 15 (What is HDR?) taught PQ and HLG as transfer functions,
the BT.2020 gamut and tone mapping into an HDR encoding; Episodes
7–8 taught sRGB and the sRGB texture/framebuffer views. Beat 1
carries the pointers.

Draft facts, for the record: VK_EXT_swapchain_colorspace is instance
extension #105 (ratified, revision 5). It extends VkColorSpaceKHR,
whose only base value — from VK_KHR_surface — is
VK_COLOR_SPACE_SRGB_NONLINEAR_KHR. The extension's values are the
Display P3 pair, the extended sRGB pair, the DCI-P3 nonlinear value
(the DCI-P3 linear name is a legacy alias of Display P3 linear), the
BT.709 pair, BT.2020 linear, HDR10 ST2084, HDR10 HLG, the Adobe RGB
pair and pass-through; a Dolby Vision value also exists but is legacy
and is deliberately not in the narration. Per the spec, pixel format
is independent of color space (some spaces really want floating-point
components to be useful), the presentation engine interprets the
components as encoded with the declared transfer function, the alpha
channel is always read as linear, and for non-sRGB spaces the
implementation does not apply the encoding — the application applies
the transfer function itself, in its shaders (writing through an sRGB
pixel format is the one implicit-encode path). None of that
bookkeeping is in the spoken text except where it serves the story.

On-screen enum spellings carried by the clips (real Vulkan
spellings): VK_COLOR_SPACE_SRGB_NONLINEAR_KHR (base Vulkan — the
default), VK_COLOR_SPACE_DISPLAY_P3_NONLINEAR_EXT /
VK_COLOR_SPACE_DISPLAY_P3_LINEAR_EXT,
VK_COLOR_SPACE_EXTENDED_SRGB_LINEAR_EXT /
VK_COLOR_SPACE_EXTENDED_SRGB_NONLINEAR_EXT,
VK_COLOR_SPACE_BT709_LINEAR_EXT / VK_COLOR_SPACE_BT709_NONLINEAR_EXT,
VK_COLOR_SPACE_BT2020_LINEAR_EXT,
VK_COLOR_SPACE_ADOBERGB_LINEAR_EXT /
VK_COLOR_SPACE_ADOBERGB_NONLINEAR_EXT,
VK_COLOR_SPACE_PASS_THROUGH_EXT,
VK_COLOR_SPACE_HDR10_ST2084_EXT, VK_COLOR_SPACE_HDR10_HLG_EXT;
VkSurfaceFormatKHR { format, colorSpace };
vkGetPhysicalDeviceSurfaceFormatsKHR; VK_EXT_hdr_metadata.
