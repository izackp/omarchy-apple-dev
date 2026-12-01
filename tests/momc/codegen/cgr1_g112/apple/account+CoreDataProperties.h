//
//  account+CoreDataProperties.h
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import "account+CoreDataClass.h"


NS_ASSUME_NONNULL_BEGIN

@interface account (CoreDataProperties)

+ (NSFetchRequest<account *> *)fetchRequest NS_SWIFT_NAME(fetchRequest());

@property (nonatomic) BOOL tags;
@property (nullable, nonatomic, copy) NSUUID *x;
@property (nullable, nonatomic, copy) NSNumber *tags8;
@property (nullable, nonatomic, copy) NSNumber *name;
@property (nonatomic) float i18n;
@property (nonatomic) int16_t my_rel4;
@property (nullable, nonatomic, retain) account *date;
@property (nullable, nonatomic, retain) Photo *info;

@end

NS_ASSUME_NONNULL_END
