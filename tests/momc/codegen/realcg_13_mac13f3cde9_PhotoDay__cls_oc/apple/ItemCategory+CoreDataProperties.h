//
//  ItemCategory+CoreDataProperties.h
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import ".ItemCategory+CoreDataClass.h"


NS_ASSUME_NONNULL_BEGIN

@interface ItemCategory (CoreDataProperties)

+ (NSFetchRequest<ItemCategory *> *)fetchRequest NS_SWIFT_NAME(fetchRequest());

@property (nonatomic) int32_t displayPriority;
@property (nullable, nonatomic, copy) NSString *identifier;
@property (nonatomic) BOOL isDigitalDownloads;
@property (nullable, nonatomic, copy) NSString *key;
@property (nullable, nonatomic, copy) NSString *name;
@property (nullable, nonatomic, copy) NSString *thumbnail;
@property (nullable, nonatomic, retain) NSSet<PriceSheetItemProduct *> *associatedPSIList;

@end

@interface ItemCategory (CoreDataGeneratedAccessors)

- (void)addAssociatedPSIListObject:(PriceSheetItemProduct *)value;
- (void)removeAssociatedPSIListObject:(PriceSheetItemProduct *)value;
- (void)addAssociatedPSIList:(NSSet<PriceSheetItemProduct *> *)values;
- (void)removeAssociatedPSIList:(NSSet<PriceSheetItemProduct *> *)values;

@end

NS_ASSUME_NONNULL_END
