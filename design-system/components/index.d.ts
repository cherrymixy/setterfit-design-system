import * as React from "react";

export type IconName = string;
export type Category = '카페' | '편의점' | '마트' | '외식' | '배달' | '베이커리' | '주유' | '쇼핑' | '뷰티' | '영화/문화' | '교통';
export type CardName = 'Z everyday' | 'ALL point' | 'Simple Plan' | '프렌즈 체크카드' | 'blue';

export interface HeaderProps {
  title?: string;
  back?: boolean;
  close?: boolean;
  onBack?: () => void;
  onClose?: () => void;
}
export declare function Header(props: HeaderProps): React.ReactElement;

export interface SearchBarProps {
  value?: string;
  placeholder?: string;
}
export declare function SearchBar(props: SearchBarProps): React.ReactElement;

export interface OnboardingProgressProps {
  step?: number;
  total?: number;
}
export declare function OnboardingProgress(props: OnboardingProgressProps): React.ReactElement;

export interface SheetHeaderProps {
  title?: string;
  sub?: string;
  close?: boolean;
}
export declare function SheetHeader(props: SheetHeaderProps): React.ReactElement;

export interface TabBarProps {
  active?: 'home' | 'store' | 'my';
}
export declare function TabBar(props: TabBarProps): React.ReactElement;

export interface ButtonProps {
  variant?: 'primary' | 'secondary';
  state?: 'default' | 'pressed' | 'disabled';
  disabled?: boolean;
  iconLeft?: () => void;
  iconRight?: () => void;
  children?: string;
  onClick?: () => void;
  children?: React.ReactNode;
}
export declare function Button(props: ButtonProps): React.ReactElement;

export interface TextLinkProps {
  children?: string;
  onClick?: () => void;
  children?: React.ReactNode;
}
export declare function TextLink(props: TextLinkProps): React.ReactElement;

export interface ClearButtonProps {
  onClick?: () => void;
}
export declare function ClearButton(props: ClearButtonProps): React.ReactElement;

export interface AddCardButtonProps {
  label?: string;
  onClick?: () => void;
}
export declare function AddCardButton(props: AddCardButtonProps): React.ReactElement;

export interface TextInputProps {
  state?: 'placeholder' | 'focus' | 'filled' | 'disabled';
  value?: string;
  placeholder?: string;
  trailing?: string;
}
export declare function TextInput(props: TextInputProps): React.ReactElement;

export interface SearchInputProps {
  state?: 'placeholder' | 'typing';
  value?: string;
  placeholder?: string;
}
export declare function SearchInput(props: SearchInputProps): React.ReactElement;

export interface NicknameFieldProps {
  state?: 'random' | 'typing' | 'error' | 'success';
  value?: string;
}
export declare function NicknameField(props: NicknameFieldProps): React.ReactElement;

export interface SelectBoxProps {
  state?: 'placeholder' | 'focus' | 'selected' | 'error' | 'disabled';
  value?: string;
  placeholder?: string;
}
export declare function SelectBox(props: SelectBoxProps): React.ReactElement;

export interface HelperTextProps {
  type?: 'default' | 'success' | 'error' | 'info';
  children?: string;
  children?: React.ReactNode;
}
export declare function HelperText(props: HelperTextProps): React.ReactElement;

export interface SegmentedProps {
  options?: string[];
  selected?: number | null;
  disabled?: boolean;
  onChange?: (index: number) => void;
}
export declare function Segmented(props: SegmentedProps): React.ReactElement;

export interface AmountSegmentedProps {
  options?: string[];
  selected?: 0 | 1;
  onChange?: (index: number) => void;
}
export declare function AmountSegmented(props: AmountSegmentedProps): React.ReactElement;

export interface AgreeRowProps {
  type?: 'all' | 'item';
  checked?: boolean;
  label?: string;
  tag?: string;
}
export declare function AgreeRow(props: AgreeRowProps): React.ReactElement;

export interface ToggleProps {
  on?: boolean;
  onChange?: () => void;
}
export declare function Toggle(props: ToggleProps): React.ReactElement;

export interface PhotoProps {
  src?: string;
  removable?: boolean;
}
export declare function Photo(props: PhotoProps): React.ReactElement;

export interface PhotoAddProps {
  count?: number;
  max?: number;
}
export declare function PhotoAdd(props: PhotoAddProps): React.ReactElement;

export interface WheelPickerProps {
  items?: string[];
  selected?: number;
}
export declare function WheelPicker(props: WheelPickerProps): React.ReactElement;

export interface CalendarDayProps {
  label?: string;
  selected?: boolean;
}
export declare function CalendarDay(props: CalendarDayProps): React.ReactElement;

export interface ListOptionProps {
  label?: string;
  selected?: boolean;
}
export declare function ListOption(props: ListOptionProps): React.ReactElement;

export interface MenuRowProps {
  icon?: IconName;
  label?: string;
  value?: string;
  chevron?: boolean;
}
export declare function MenuRow(props: MenuRowProps): React.ReactElement;

export interface CheckOptionProps {
  label?: string;
  checked?: boolean;
}
export declare function CheckOption(props: CheckOptionProps): React.ReactElement;

export interface AccordionProps {
  question?: string;
  answer?: string;
  open?: boolean;
  onToggle?: () => void;
}
export declare function Accordion(props: AccordionProps): React.ReactElement;

export interface SortDropdownProps {
  options?: string[];
  selected?: number;
}
export declare function SortDropdown(props: SortDropdownProps): React.ReactElement;

export interface SelectOptionProps {
  label?: string;
  selected?: boolean;
}
export declare function SelectOption(props: SelectOptionProps): React.ReactElement;

export interface DropdownOptionProps {
  label?: string;
  selected?: boolean;
}
export declare function DropdownOption(props: DropdownOptionProps): React.ReactElement;

export interface CardStatusBadgeProps {
  status?: '실적 미입력' | '한도 소진' | '조건 없음' | '실적 달성' | '실적 미달성' | '혜택 찾는 중';
  message?: string;
}
export declare function CardStatusBadge(props: CardStatusBadgeProps): React.ReactElement;

export interface BenefitBadgeProps {
  type?: 'small' | 'default' | 'withCount' | 'withCard';
  label?: string;
  count?: number;
  card?: string;
}
export declare function BenefitBadge(props: BenefitBadgeProps): React.ReactElement;

export interface InquiryStatusBadgeProps {
  status?: 'waiting' | 'done';
}
export declare function InquiryStatusBadge(props: InquiryStatusBadgeProps): React.ReactElement;

export interface FilterChipProps {
  label?: string;
  selected?: boolean;
  onClick?: () => void;
}
export declare function FilterChip(props: FilterChipProps): React.ReactElement;

export interface ToastProps {
  type?: 'success' | 'error';
  message?: string;
}
export declare function Toast(props: ToastProps): React.ReactElement;

export interface StatusToastProps {
  type?: 'success' | 'fail';
  message?: string;
}
export declare function StatusToast(props: StatusToastProps): React.ReactElement;

export interface NoticeProps {
  children?: string;
  children?: React.ReactNode;
}
export declare function Notice(props: NoticeProps): React.ReactElement;

export interface GuideBannerProps {
  children?: string;
  children?: React.ReactNode;
}
export declare function GuideBanner(props: GuideBannerProps): React.ReactElement;

export interface WarningBoxProps {
  children?: string;
  children?: React.ReactNode;
}
export declare function WarningBox(props: WarningBoxProps): React.ReactElement;

export interface InfoBoxProps {
  title?: string;
  children?: string;
  children?: React.ReactNode;
}
export declare function InfoBox(props: InfoBoxProps): React.ReactElement;

export interface CardThumbnailProps {
  card?: 'Z everyday' | 'ALL point' | 'Simple Plan' | '프렌즈 체크카드' | 'blue';
  size?: 'tall' | 's' | 'm' | 'l' | 'mini';
}
export declare function CardThumbnail(props: CardThumbnailProps): React.ReactElement;

export interface ManageCardItemProps {
  issuer?: string;
  headline?: string;
  meta?: string;
  card?: string;
  baseDate?: string;
}
export declare function ManageCardItem(props: ManageCardItemProps): React.ReactElement;

export interface SwipeDeleteProps {
  onDelete?: () => void;
}
export declare function SwipeDelete(props: SwipeDeleteProps): React.ReactElement;

export interface HomeBannerProps {
  type?: 'recommend' | 'checking' | 'register';
  title?: string;
  description?: () => void;
  cta?: string;
  category?: string;
}
export declare function HomeBanner(props: HomeBannerProps): React.ReactElement;

export interface MyCardProps {
  name?: string;
  meta?: string;
  card?: string;
  status?: string;
}
export declare function MyCard(props: MyCardProps): React.ReactElement;

export interface RecentStoreProps {
  title?: 'chip' | 'text';
  store?: string;
  benefit?: string;
  card?: string;
}
export declare function RecentStore(props: RecentStoreProps): React.ReactElement;

export interface SectionTitleProps {
  title?: string;
  count?: number;
  link?: string | false;
}
export declare function SectionTitle(props: SectionTitleProps): React.ReactElement;

export interface MypageStatProps {
  label?: string;
  value?: number | string;
  unit?: string;
}
export declare function MypageStat(props: MypageStatProps): React.ReactElement;

export interface StoreListItemProps {
  category?: string;
  name?: string;
  benefit?: string;
  more?: number;
}
export declare function StoreListItem(props: StoreListItemProps): React.ReactElement;

export interface StoreRecentItemProps {
  name?: string;
  category?: string;
  benefit?: string;
  card?: string;
}
export declare function StoreRecentItem(props: StoreRecentItemProps): React.ReactElement;

export interface ResultMetaProps {
  count?: number;
  sort?: string;
}
export declare function ResultMeta(props: ResultMetaProps): React.ReactElement;

export interface StoreRowProps {
  state?: 'expanded' | 'collapsed' | 'noBenefit';
  category?: string;
  name?: string;
  meta?: string;
  card?: string;
  benefit?: string;
}
export declare function StoreRow(props: StoreRowProps): React.ReactElement;

export interface CardBenefitProps {
  recommended?: boolean;
  name?: string;
  meta?: string;
  benefit?: string;
  card?: string;
}
export declare function CardBenefit(props: CardBenefitProps): React.ReactElement;

export interface SuggestionProps {
  type?: 'card' | 'direct' | 'store';
  label?: string;
  query?: string;
  category?: string;
}
export declare function Suggestion(props: SuggestionProps): React.ReactElement;

export interface CategoryIconProps {
  category?: string;
  disabled?: boolean;
  size?: number;
}
export declare function CategoryIcon(props: CategoryIconProps): React.ReactElement;

export interface IconProps {
  name?: string;
  size?: number;
  color?: string;
}
export declare function Icon(props: IconProps): React.ReactElement;

export interface IllustrationProps {
  type?: 'category' | 'empty';
  name?: Category | 'Card' | 'Search' | 'Store';
  size?: number;
}
export declare function Illustration(props: IllustrationProps): React.ReactElement;

export interface LogoProps {
  variant?: 'blue' | 'white' | 'mark';
  height?: number;
}
export declare function Logo(props: LogoProps): React.ReactElement;

export interface CardCompanyLogoProps {
  company?: string;
  size?: number;
  round?: boolean;
}
export declare function CardCompanyLogo(props: CardCompanyLogoProps): React.ReactElement;

export interface EmptyStateProps {
  illust?: 'Card' | 'Search' | 'Store';
  title?: string;
  description?: string;
}
export declare function EmptyState(props: EmptyStateProps): React.ReactElement;
