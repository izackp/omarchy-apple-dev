//
//  Dog+CoreDataProperties.h
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import "Dog+CoreDataClass.h"


NS_ASSUME_NONNULL_BEGIN

@interface Dog (CoreDataProperties)

+ (NSFetchRequest<Dog *> *)fetchRequest NS_SWIFT_NAME(fetchRequest());

@property (nullable, nonatomic, copy) NSNumber *i18n;
@property (nullable, nonatomic, copy) NSString *x;
@property (nullable, nonatomic, copy) NSURL *beta;
@property (nullable, nonatomic, retain) NSData *kappa8;
@property (nullable, nonatomic, retain) B *value2;
@property (nullable, nonatomic, retain) NSSet<account *> *tags;
@property (nullable, nonatomic, retain) Thing *NSThing1;

@end

@interface Dog (CoreDataGeneratedAccessors)

- (void)addTagsObject:(account *)value;
- (void)removeTagsObject:(account *)value;
- (void)addTags:(NSSet<account *> *)values;
- (void)removeTags:(NSSet<account *> *)values;

@end

NS_ASSUME_NONNULL_END
